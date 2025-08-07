from typing import List, Optional, Any
from pydantic import BaseModel, model_validator, Field, ConfigDict, field_validator
from src.schemas.fat_secret_schemas.base import BaseRecipe, PaginatedResponse
from src.schemas.fat_secret_schemas.base import Serving, RecipeSummary


# Models for the 'directions' nested list
class Direction(BaseModel):
    direction_number: int
    direction_description: str

    @field_validator('direction_number', mode='before')
    @classmethod
    def coerce_str_to_int(cls, v: Any) -> int:
        return int(v)

class DirectionListWrapper(BaseModel):
    direction: List

# Model for the 'ingredients' nested list
class Ingredient(BaseModel):
    food_id: int  # The critical link to the Food entity
    serving_id: int # The link to a specific serving of that food
    ingredient_description: str

    @field_validator('food_id', 'serving_id', mode='before')
    @classmethod
    def coerce_ids_to_int(cls, v: Any) -> int:
        return int(v)

class IngredientListWrapper(BaseModel):
    ingredient: List[Ingredient]

# Wrapper for the 'serving_sizes' list
class RecipeServingSizesWrapper(BaseModel):
    serving: List

# The main detailed recipe model
class RecipeDetailed(RecipeSummary):
    directions: DirectionListWrapper
    ingredients: IngredientListWrapper
    # Use an alias to map the API's 'serving_sizes' key to a more consistent internal name
    servings: RecipeServingSizesWrapper = Field(alias='serving_sizes')

# The final top-level response model
class RecipeGetResponse(BaseModel):
    recipe: RecipeDetailed


class RecipeDetailed(RecipeSummary):
    #... other fields...
    servings: RecipeServingSizesWrapper = Field(alias='serving_sizes')

    model_config = ConfigDict(
        populate_by_name=True,
        extra='ignore',
    )

class RecipeSummary(BaseRecipe):
    recipe_image: Optional[str]
    recipe_description: Optional[str]

class RecipeListWrapper(BaseModel):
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