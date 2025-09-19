from fastapi import HTTPException, status
from typing import List, Any, Union, Dict
from pydantic import ValidationError, BaseModel

from ..domain.nutrients_profile import NutrientsProfile
from ..domain.dietary_profile import DietaryProfile
from .edamam_service import EdamamService
from .fat_secret_service import FatSecretService
from .translator import InformationTranslator
from ..schemas.user_schemas import UserParametersInput
from ..schemas.edamam_schemas.edamam_response_schemas import MealPlanResponse, RecipesGetResponse, Recipe, MealBranch
from ..schemas.enums import ResponseStatusEdamam, ModeFromMealPlanToRecipe
from ..schemas.fat_secret_schemas.foods import FoodsSearchResponseWrapper, FoodDetails
from ..schemas.food_schemas import ChangeOrGetRecipeWithFood
from ..schemas.meal_plan_schemas import ChangeOrGetMealPlanWithRecipe


class NutritionPlanService:
    """
    Service to manage nutrition plans, integrating FilterStartingPlans rules 
    with Edamam API to create personalized 7-day nutrition plans.
    """

    def __init__(self, user: UserParametersInput):
        self.edamam_service = EdamamService()
        self.user = user
        self.dietary_constraints = DietaryProfile(self.user)
        self.nutrients_constraints = NutrientsProfile(self.user)
        self.translator = InformationTranslator()
        self.fat_secret = FatSecretService()
    
    async def create_personalized_meal_plan(self) -> MealPlanResponse:
        """
        Creates a complete 7-day personalized meal plan by fetching a basic plan
        and then enriching it with detailed recipe and ingredient data.
        """
        try:
            # 1. Get nutrition constraints based on user profile
            builded_request = self.translator.construct_request_meal_plan(self.dietary_constraints,self.nutrients_constraints,self.user)
            
            # 2. Get the basic meal plan structure with recipe URIs from Edamam
            meal_plan_response = await self.edamam_service.get_meal_planner(builded_request)

            # 3. Enrich the meal plan with detailed recipe and ingredient info
            meal_plan_updated = await self.get_meal_planner_details(meal_plan_response)
            
            return meal_plan_updated

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to create personalized meal plan: {str(e)}"
            )
        finally:
            # 4. Ensure clients are closed
            await self.close()

    def find_and_collect_recipe_placeholders(self, node: Any, targets: List[Dict]) -> None:
        """
        Recursively traverses a nested dictionary/list structure to find all 
        dictionary nodes that act as recipe placeholders (i.e., contain the 'assigned' key)
        and collects direct references to them.
        """
        # Base case: we found our target key in a dictionary.
        if isinstance(node, dict) and "assigned" in node:
            targets.append(node)
            return # Stop further recursion in this branch

        # Recursive step for dictionaries: iterate over values.
        if isinstance(node, dict):
            for value in node.values():
                self.find_and_collect_recipe_placeholders(value, targets)
        # Recursive step for lists: iterate over items.
        elif isinstance(node, list):
            for item in node:
                self.find_and_collect_recipe_placeholders(item, targets)

    async def get_meal_planner_details(self, meal_planner: MealPlanResponse) -> MealPlanResponse:
        """
        Enriches a MealPlanResponse with detailed recipe and ingredient information.

        This method orchestrates the enrichment process:
        1. Converts the Pydantic model to a dictionary for easy manipulation.
        2. Traverses the structure to find all recipe URI placeholders.
        3. Fetches all recipes in a single batch request from the Edamam API.
        4. For each recipe, fetches detailed nutritional data for its ingredients via the FatSecret API.
        5. Injects the fully enriched recipe objects back into the original structure.
        6. Validates and returns the final, enriched meal plan object.
        """
        # 1. Convert to dict to allow in-place modification
        meal_plan_dict = meal_planner.model_dump()

        # 2. Find all recipe placeholder nodes in the meal plan structure
        recipe_placeholders = []
        self.find_and_collect_recipe_placeholders(meal_plan_dict, recipe_placeholders)

        if not recipe_placeholders:
            return meal_planner  # Return original if no recipes found

        # 3. Extract unique URIs and fetch all recipes in one batch
        recipe_uris = list(set([node['assigned'] for node in recipe_placeholders]))
        detailed_recipes_response = await self.edamam_service.get_recipes_by_uri(recipe_uris)

        if not detailed_recipes_response or not detailed_recipes_response.hits:
            return meal_planner # Return original if Edamam finds no recipes

        # 4. Enrich each recipe with ingredient details and create a URI-to-recipe map
        enriched_recipe_map: Dict[str, Recipe] = {}
        for hit in detailed_recipes_response.hits:
            if hit and hit.recipe and hit.recipe.uri:
                # Fetch detailed food info for each ingredient in the recipe
                enriched_recipe = await self.enrich_recipe_with_food_details(hit.recipe)
                enriched_recipe_map[hit.recipe.uri] = enriched_recipe
            
        # 5. Inject the enriched recipes back into the meal plan structure
        for placeholder in recipe_placeholders:
            uri = placeholder.get("assigned")
            if uri in enriched_recipe_map:
                # The placeholder is a direct reference to a dict within meal_plan_dict.
                # Clearing and updating it modifies the main dict in place.
                placeholder.clear()
                placeholder.update(enriched_recipe_map[uri].model_dump())

        # 6. Re-parse the modified dictionary back into a Pydantic model for validation
        try:
            return MealPlanResponse.model_validate(meal_plan_dict)
        except ValidationError as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to validate the enriched meal plan: {str(e)}"
            )

    async def enrich_recipe_with_food_details(self, recipe: Recipe) -> Recipe:
        """
        Enriches a single recipe by searching for detailed nutritional information
        for each of its ingredients using the FatSecret service.
        """
        if not recipe or not recipe.ingredients:
            return recipe

        for ingredient in recipe.ingredients:
            try:
                food_candidates = await self.fat_secret.search_foods(search_expression=ingredient.text)
                # Assign the best food match, which can be None if nothing is found
                ingredient.food_details = self.get_best_food_by_search(food_candidates)
            except Exception:
                # For robustness, we assign None and continue to the next ingredient
                ingredient.food_details = None
        return recipe

    def get_best_food_by_search(self, foods_found: FoodsSearchResponseWrapper) -> Union[FoodDetails, None]:
        """
        Selects the most relevant food item from a search result.
        For simplicity, it returns the first result. Returns None if no results.
        """
        if foods_found and foods_found.foods_search and foods_found.foods_search.results and foods_found.foods_search.results.food:
            return foods_found.foods_search.results.food[0]
        return None
        
    async def close(self):
        """Closes the HTTP clients for Edamam and FatSecret services."""
        try:
            await self.edamam_service.close_client()
            await self.fat_secret.close_client()
        except Exception as e:
            # In a real application, you would log this error.
            print(f"Failed to close HTTP clients: {str(e)}")
