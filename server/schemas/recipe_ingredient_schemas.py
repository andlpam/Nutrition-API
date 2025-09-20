from pydantic import BaseModel, Field, ConfigDict, BeforeValidator
from typing import Optional, List, TYPE_CHECKING, Annotated
from ..schemas.enums import MetricServingUnit
from datetime import datetime
from .edamam_schemas.validators import val_metric_serving_unit

if TYPE_CHECKING:
    from .food_schemas import FoodList

class RecipeIngredientBase(BaseModel):
    """Base schema for recipe ingredients"""
    food_id: int = Field(..., description="ID of the food item")
    recipe_id: int = Field(..., description="ID of the recipe")
    quantity: float = Field(..., gt=0, description="Quantity of the ingredient")
    unit: Annotated[Optional[MetricServingUnit], BeforeValidator(val_metric_serving_unit)] = None
    notes: Optional[str] = Field(None, max_length=500, description="Additional notes about the ingredient")

class RecipeIngredientCreate(RecipeIngredientBase):
    """Schema for creating a recipe ingredient"""
    pass

class RecipeIngredientUpdate(BaseModel):
    """Schema for updating a recipe ingredient"""
    quantity: Optional[float] = Field(None, gt=0, description="Quantity of the ingredient")
    unit: Annotated[Optional[MetricServingUnit], BeforeValidator(val_metric_serving_unit)] = None
    notes: Optional[str] = Field(None, max_length=500, description="Additional notes about the ingredient")

class RecipeIngredientRead(RecipeIngredientBase):
    """Schema for reading a recipe ingredient"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class RecipeIngredientList(BaseModel):
    """Schema for listing recipe ingredients"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    food_id: int
    recipe_id: int
    quantity: float
    unit: Annotated[Optional[MetricServingUnit], BeforeValidator(val_metric_serving_unit)]
    notes: Optional[str] = None

# Schema that includes food information
class RecipeIngredientWithFood(RecipeIngredientRead):
    """Schema for recipe ingredient with food details"""
    food: "FoodList"

class RecipeWithIngredients(BaseModel):
    """Schema for recipe with its ingredients"""
    model_config = ConfigDict(from_attributes=True)

    from .recipe_schemas import RecipeRead

    recipe: "RecipeRead"
    ingredients: List[RecipeIngredientWithFood] = []

class FoodWithRecipes(BaseModel):
    """Schema for food with recipes that use it"""
    model_config = ConfigDict(from_attributes=True)

    from .food_schemas import FoodRead

    food: "FoodRead"
    used_in_recipes: List[RecipeIngredientRead] = []