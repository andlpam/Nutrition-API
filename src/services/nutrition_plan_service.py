
from fastapi import HTTPException, status
from typing import List, Any, Union
from ..domain.nutrients_constraints import NutrientsConstraints
from .edamam_service import EdamamService
from .fat_secret_service import FatSecretService
from .translator import InformationTranslator
from ..schemas.user_schemas import UserParametersInput
from ..schemas.edamam_schemas.edamam_response_schemas import MealPlanResponse, RecipesGetResponse, Recipe, MealBranch
from ..schemas.enums import ResponseStatusEdamam, ModeFromMealPlanToRecipe
from ..schemas.fat_secret_schemas.foods import FoodsSearchResponseWrapper, FoodDetails
from ..schemas.food_schemas import ChangeOrGetRecipeWithFood
from ..schemas.meal_plan_schemas import ChangeOrGetMealPlanWithRecipe
from pydantic import ValidationError
class NutritionPlanService:
    """
    Service to manage nutrition plans, integrating FilterStartingPlans rules 
    with Edamam API to create personalized 7-day nutrition plans
    """

    def __init__(self, user: UserParametersInput):
        self.edamam_service = EdamamService()
        self.translator = InformationTranslator()
        self.fat_secret = FatSecretService()
        self.user = user
    
    async def create_personalized_meal_plan(self) -> MealPlanResponse:
        """
        Create a complete 7-day personalized meal plan using FilterStartingPlans rules
        and Edamam API integration
        """
        try:
            # Initialize the filter with user information
            filter_plans = NutrientsConstraints(self.user)
            
            # Get nutrition constraints based on user profile
            builded_request = self.translator.construct_request_meal_plan(filter_plans)
            
            meal_plan_response = await self.edamam_service.get_meal_planner(builded_request)

            # From each meal plan get the uri of the recipes
            recipes_list_uri = self.get_or_change_recipes_from_meal_planner(meal_plan_response, ChangeOrGetMealPlanWithRecipe(mode=ModeFromMealPlanToRecipe.GET, recipe=None))

            detailed_recipes = await self.edamam_service.get_recipes_by_uri(recipes_list_uri)

            meal_plan_updated = await self.change_meal_plan_details(detailed_recipes=detailed_recipes, meal_planner=meal_plan_response)
            
            await self.close()
            
            return meal_plan_updated

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to create personalized meal plan: {str(e)}"
            )

    def aux_get_or_change_recipes(self, node:Any, mode : ChangeOrGetMealPlanWithRecipe) -> Union[list,Any]:

        # Base case 1: We found our target key in a dictionary.
        if isinstance(node,dict) and "assigned" in node:
            if mode.mode == ModeFromMealPlanToRecipe.GET:
                return [node["assigned"]]
            elif mode.mode == ModeFromMealPlanToRecipe.CHANGE and mode.recipe.uri and mode.recipe.uri == node["assigned"]:
                node["assigned"] = mode.recipe
                return node
            
        found_uris = []
        # Recursive step for dictionaries: iterate over values.
        if isinstance(node,dict):
            for key,value in node.items():
                if mode.mode == ModeFromMealPlanToRecipe.GET:
                    found_uris.extend(self.aux_get_or_change_recipes(value, mode))
                else:
                    node[key] = self.aux_get_or_change_recipes(value, mode)

        # Recursive step for lists: iterate over items
        elif isinstance(node,list):
            if mode.mode == ModeFromMealPlanToRecipe.GET:
                for item in node:
                    found_uris.extend(self.aux_get_or_change_recipes(item, mode))
            else:
                for i in range(len(node)):
                    node[i] = self.aux_get_or_change_recipes(node[i], mode)

        # Return the list of URIs found at this level and below.
        if mode.mode == ModeFromMealPlanToRecipe.GET:
            return found_uris
        else:
            return node
            
    def get_or_change_recipes_from_meal_planner(self, meal_planner: MealPlanResponse, mode: ChangeOrGetMealPlanWithRecipe) -> Union[List[str], MealPlanResponse]:
        """Extract recipe URIs from meal plan response"""
        
        uris = []
        if meal_planner.status == ResponseStatusEdamam.OK and meal_planner.selection is not None:    
            for i in range(len(meal_planner.selection)):
                selection_dict = meal_planner.selection[i].model_dump(by_alias=True)
                if mode.mode == ModeFromMealPlanToRecipe.GET:
                    uris.extend(self.aux_get_or_change_recipes(selection_dict, mode))
                else:
                    #Modify the selection_dict to put the recipes in there
                    selection_dict = self.aux_get_or_change_recipes(selection_dict, mode)
                    #Now I wantc to convert back to MealBranch
                    try:
                        meal_planner.selection[i] = MealBranch.model_validate(selection_dict)
                    except ValidationError as e:
                        print(e)
                        

        #Use 'if not uris' to check for emptiness and 'raise' the error.
        if len(uris) == 0 and mode.mode == ModeFromMealPlanToRecipe.GET:
            raise ValueError
        elif mode.mode == ModeFromMealPlanToRecipe.GET:
            return uris
        else:
            return meal_planner

    """Extract the foods from the recipe or change a recipe with food details"""
    def get_or_change_foods_from_recipe(self, recipe: Recipe, mode : ChangeOrGetRecipeWithFood) -> Union[List[ChangeOrGetRecipeWithFood], Recipe]:
        """Extract foods from recipe"""
        if recipe is not None and isinstance(recipe,dict):
            if mode.mode == ModeFromMealPlanToRecipe.GET:
                foods_expression = [ChangeOrGetRecipeWithFood(food_expression=ingredient.text, recipe=recipe) if ingredient else ValueError("One or more ingredients are null") for ingredient in recipe.ingredients]
                return foods_expression
            elif mode.mode == ModeFromMealPlanToRecipe.CHANGE and mode.food_details is not None:
                recipe.ingredients.food_details = mode.food_details
                return recipe
                
        raise ValueError("Extracting the foods or changing the recipe went wrong.")

    def get_or_change_foods_from_recipes(self, recipes: RecipesGetResponse, mode : ChangeOrGetRecipeWithFood) -> Union[List[ChangeOrGetRecipeWithFood], RecipesGetResponse]:
        foods = []
        if recipes is not None and isinstance(recipes,dict):
            if recipes.hits is not None and isinstance(recipes.hits, list):
                
                if mode.mode == ModeFromMealPlanToRecipe.GET:
                    foods.extend(self.get_or_change_foods_from_recipe(hit.recipe, mode) 
                                 for hit in recipes.hits if hit and hit.recipe)
                    return foods
                
                else:
                    for i in range(len(recipes.hits)):
                        if recipes.hits[i] and recipes.hits[i].recipe:
                            recipes.hits[i].recipe = self.get_or_change_foods_from_recipe(recipes.hits[i].recipe, mode)
                    return recipes
        return ValueError("Response is null or hits is null!")
    
    
    def get_best_food_by_search(foods_found: FoodsSearchResponseWrapper) -> FoodDetails:
        """For simplicity we choose the first one, that's better related to what we want"""
        if foods_found and foods_found.foods_search and foods_found.foods_search.results and foods_found.foods_search.results.food:
            return foods_found.foods_search.results.food[0]
            
            
    async def change_meal_plan_details(self, detailed_recipes: RecipesGetResponse, meal_planner: MealPlanResponse) -> MealPlanResponse:
        expressions_for_foods = self.get_or_change_foods_from_recipes(detailed_recipes, mode=ChangeOrGetRecipeWithFood())
    
        if len(expressions_for_foods) == 0:
            ValueError("No foods inside the recipes. Somethin is wrong")
            
        #Create a copy of the mealplanner to update
        meal_planner_updated = meal_planner
        #Loop for changing the meal planner
        for exp in expressions_for_foods:
            #Search for the details of the best food
            response_search = await self.fat_secret.search_foods(search_expression=exp.foods_expression)
            food_details = self.get_best_food_by_search(response_search)
            #put the details in the schema to change
            exp.food_details = food_details
            exp.mode = ModeFromMealPlanToRecipe.CHANGE
            #change the food in the recipe schema
            recipe_response = self.get_or_change_foods_from_recipe(exp.recipe, mode=exp)
            #change the recipe in the meal plan
            meal_planner_updated = self.get_or_change_recipes_from_meal_planner(meal_planner=meal_planner_updated, mode =ChangeOrGetMealPlanWithRecipe(mode=ModeFromMealPlanToRecipe.CHANGE, recipe=recipe_response))
        
        return meal_planner_updated
            
    async def close(self):
        """Close the Edamam service client"""
        try:
            await self.edamam_service.close_client()
            await self.fat_secret.close_client()
        except Exception as e:
            raise HTTPException(
                status_code=status.WS_1006_ABNORMAL_CLOSURE,
                detail=f"Couldn't close the edamam or fat secret client. {str(e)}"
            )
            
