from pydantic import BaseModel, Field, ConfigDict, HttpUrl, BeforeValidator
from typing import Annotated, Optional, List, TYPE_CHECKING
from datetime import datetime
from .enums import SourceTypes, MetricServingUnit, ModeFromMealPlanToRecipe
from .fat_secret_schemas.foods import FoodDetails
from ..schemas.edamam_schemas.edamam_response_schemas import Recipe
if TYPE_CHECKING:
    from .recipe_ingredient_schemas import RecipeIngredientRead
from .edamam_schemas.validators import val_metric_serving_unit
class FoodBase(BaseModel):
    """Base food schema with common fields"""
    name: str = Field(..., max_length=200, description="Name of the food item")
    brand: Optional[str] = Field(None, max_length=100, description="Brand name")
    description: Optional[str] = Field(None, max_length=500, description="Food description")

    # Nutritional information per 100g
    calories_per_100g: Optional[float] = Field(None, ge=0, description="Calories per 100g")
    protein_per_100g: Optional[float] = Field(None, ge=0, description="Protein per 100g in grams")
    carbs_per_100g: Optional[float] = Field(None, ge=0, description="Carbohydrates per 100g in grams")
    fat_per_100g: Optional[float] = Field(None, ge=0, description="Fat per 100g in grams")
    fiber_per_100g: Optional[float] = Field(None, ge=0, description="Fiber per 100g in grams")
    sugar_per_100g: Optional[float] = Field(None, ge=0, description="Sugar per 100g in grams")
    sodium_per_100g: Optional[float] = Field(None, ge=0, description="Sodium per 100g in mg")

    # Serving information
    serving_size_g: Optional[float] = Field(None, gt=0, description="Default serving size in grams")
    serving_unit: Annotated[Optional[MetricServingUnit], BeforeValidator(val_metric_serving_unit)] = None

    # Source and identification
    source_type: SourceTypes = Field(..., description="Source of the food data")
    external_id: Optional[str] = Field(None, max_length=100, description="External API ID")
    barcode: Optional[str] = Field(None, max_length=50, description="Product barcode")

    # Additional information
    category: Optional[str] = Field(None, max_length=100, description="Food category")
    image_url: Optional[str] = Field(None, max_length=500, description="Food image URL")

    is_active: bool = Field(True, description="Whether the food item is active")

class FoodCreate(FoodBase):
    """Schema for creating a new food item"""
    pass

class FoodUpdate(BaseModel):
    """Schema for updating a food item"""
    name: Optional[str] = Field(None, max_length=200, description="Name of the food item")
    brand: Optional[str] = Field(None, max_length=100, description="Brand name")
    description: Optional[str] = Field(None, max_length=500, description="Food description")

    # Nutritional information per 100g
    calories_per_100g: Optional[float] = Field(None, ge=0, description="Calories per 100g")
    protein_per_100g: Optional[float] = Field(None, ge=0, description="Protein per 100g in grams")
    carbs_per_100g: Optional[float] = Field(None, ge=0, description="Carbohydrates per 100g in grams")
    fat_per_100g: Optional[float] = Field(None, ge=0, description="Fat per 100g in grams")
    fiber_per_100g: Optional[float] = Field(None, ge=0, description="Fiber per 100g in grams")
    sugar_per_100g: Optional[float] = Field(None, ge=0, description="Sugar per 100g in grams")
    sodium_per_100g: Optional[float] = Field(None, ge=0, description="Sodium per 100g in mg")

    # Serving information
    serving_size_g: Optional[float] = Field(None, gt=0, description="Default serving size in grams")
    serving_unit: Annotated[Optional[MetricServingUnit], BeforeValidator(val_metric_serving_unit)] = None

    # Source and identification
    source_type: Optional[SourceTypes] = Field(None, description="Source of the food data")
    external_id: Optional[str] = Field(None, max_length=100, description="External API ID")
    barcode: Optional[str] = Field(None, max_length=50, description="Product barcode")

    # Additional information
    category: Optional[str] = Field(None, max_length=100, description="Food category")
    image_url: Optional[str] = Field(None, max_length=500, description="Food image URL")

    is_active: Optional[bool] = Field(None, description="Whether the food item is active")

class FoodRead(FoodBase):
    """Schema for reading a food item"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class FoodList(BaseModel):
    """Schema for listing food items"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    brand: Optional[str] = None
    calories_per_100g: Optional[float] = None
    protein_per_100g: Optional[float] = None
    source_type: SourceTypes
    category: Optional[str] = None
    is_active: bool
    created_at: datetime

class FoodWithRecipes(FoodRead):
    """Schema for food item with recipes that use it"""
    used_in_recipes: List["RecipeIngredientRead"] = []
    
    
class ChangeOrGetRecipeWithFood(BaseModel):
    model_config = ConfigDict(from_attributes=True,
                              strict=True,
                              extra="ignore")
    food_expression: Optional[str] = None
    recipe: Optional[Recipe] = None
    food_details: Optional[FoodDetails] = None
    mode : Optional[ModeFromMealPlanToRecipe] = ModeFromMealPlanToRecipe.GET


"""
"food_expression: "chicken breast from lidl"
"recipe uri: "http://www.edamam.com/ontologies/edamam.owl#recipe_1234567890abcdef"
"""