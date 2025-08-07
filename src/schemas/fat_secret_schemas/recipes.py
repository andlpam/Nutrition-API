from typing import List, Optional, Any
from pydantic import BaseModel, model_validator, Field, ConfigDict, field_validator
from .base import BaseRecipe, PaginatedResponse, BaseModelConfig


# Recipe summary model
class RecipeSummary(BaseRecipe):
    recipe_image: Optional[str] = None
    recipe_description: Optional[str] = None

# Models for the 'directions' nested list
class Direction(BaseModelConfig):
    direction_number: int
    direction_description: str

    @field_validator('direction_number', mode='before')
    @classmethod
    def coerce_str_to_int(cls, v: Any) -> int:
        return int(v)

class DirectionListWrapper(BaseModelConfig):
    direction: List

# Model for the 'ingredients' nested list
class Ingredient(BaseModelConfig):
    food_id: int  # The critical link to the Food entity
    serving_id: int # The link to a specific serving of that food
    ingredient_description: str

    @field_validator('food_id', 'serving_id', mode='before')
    @classmethod
    def coerce_ids_to_int(cls, v: Any) -> int:
        return int(v)

class IngredientListWrapper(BaseModelConfig):
    ingredient: List[Ingredient]

# Wrapper for the 'serving_sizes' list
class RecipeServingSizesWrapper(BaseModelConfig):
    serving: List

# The main detailed recipe model
class RecipeDetailed(RecipeSummary):
    
    directions: DirectionListWrapper
    ingredients: IngredientListWrapper
    # Use an alias to map the API's 'serving_sizes' key to a more consistent internal name
    servings: RecipeServingSizesWrapper = Field(alias='serving_sizes')
    

# The final top-level response model
class RecipeGetResponse(BaseModelConfig):
    recipe: RecipeDetailed




class RecipeListWrapper(BaseModelConfig):
    recipe: List

class RecipesSearchResponse(PaginatedResponse):
    recipe: RecipeListWrapper

    @model_validator(mode='before')
    @classmethod
    def unnest_recipes_search(cls, data: Any) -> Any:
        if isinstance(data, dict) and 'recipes' in data:
            search_data = data['recipes']
            # The top-level response for recipe search is flatter
            # so we can directly use its fields.
            return search_data
        return data