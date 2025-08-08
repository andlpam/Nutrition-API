
from uuid import uuid4
from pydantic import BaseModel, Field, AliasChoices, EmailStr, UUID5, ValidationError, ConfigDict, HttpUrl
from typing import Optional, List
from datetime import datetime
from .enums import SourceTypes

class FoodBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    # Basic information
    name: str
    brand_name: Optional[str] = None
    food_type: Optional[str] = None
    food_category: Optional[str] = None
    
    # External API identifiers
    edamam_food_id: Optional[str] = None
    fat_secret_food_id: Optional[str] = None
    edamam_uri: Optional[str] = None
    
    # Nutritional information per 100g
    calories_per_100g: Optional[float] = None
    protein_per_100g: Optional[float] = None
    carbs_per_100g: Optional[float] = None
    fat_per_100g: Optional[float] = None
    fiber_per_100g: Optional[float] = None
    sugar_per_100g: Optional[float] = None
    
    # Fat breakdown
    saturated_fat_per_100g: Optional[float] = None
    monounsaturated_fat_per_100g: Optional[float] = None
    polyunsaturated_fat_per_100g: Optional[float] = None
    trans_fat_per_100g: Optional[float] = None
    
    # Minerals (mg per 100g)
    sodium_per_100g: Optional[float] = None
    potassium_per_100g: Optional[float] = None
    calcium_per_100g: Optional[float] = None
    iron_per_100g: Optional[float] = None
    
    # Vitamins
    vitamin_a_per_100g: Optional[float] = None
    vitamin_c_per_100g: Optional[float] = None
    vitamin_d_per_100g: Optional[float] = None
    
    # Serving information
    serving_size_g: Optional[float] = None
    serving_description: Optional[str] = None
    
    # Properties
    is_cooked: Optional[bool] = False
    is_liquid: Optional[bool] = False
    
    # Labels (as lists for easier handling)
    diet_labels: Optional[List[str]] = None
    health_labels: Optional[List[str]] = None
    cautions: Optional[List[str]] = None
    
    # Images
    image_url: Optional[HttpUrl] = None
    thumbnail_url: Optional[HttpUrl] = None
    
    # Source
    source: SourceTypes = SourceTypes.GENERIC

class FoodCreate(FoodBase):
    pass

class FoodUpdate(BaseModel):
    name: Optional[str] = None
    brand_name: Optional[str] = None
    food_type: Optional[str] = None
    food_category: Optional[str] = None
    
    calories_per_100g: Optional[float] = None
    protein_per_100g: Optional[float] = None
    carbs_per_100g: Optional[float] = None
    fat_per_100g: Optional[float] = None
    fiber_per_100g: Optional[float] = None
    sugar_per_100g: Optional[float] = None
    
    saturated_fat_per_100g: Optional[float] = None
    sodium_per_100g: Optional[float] = None
    potassium_per_100g: Optional[float] = None
    calcium_per_100g: Optional[float] = None
    
    serving_size_g: Optional[float] = None
    serving_description: Optional[str] = None
    
    is_cooked: Optional[bool] = None
    is_liquid: Optional[bool] = None
    
    diet_labels: Optional[List[str]] = None
    health_labels: Optional[List[str]] = None
    cautions: Optional[List[str]] = None
    
    image_url: Optional[HttpUrl] = None
    source: Optional[SourceTypes] = None
    
class FoodRead(FoodBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class RecipeBase(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    # Basic information
    name: str
    description: Optional[str] = None
    source: Optional[str] = None
    url: Optional[HttpUrl] = None
    
    # External API identifiers
    edamam_uri: Optional[str] = None
    fat_secret_recipe_id: Optional[str] = None
    
    # Recipe details
    yield_servings: Optional[int] = None
    total_time_minutes: Optional[float] = None
    prep_time_minutes: Optional[float] = None
    cook_time_minutes: Optional[float] = None
    
    # Classification
    cuisine_types: Optional[List[str]] = None
    meal_types: Optional[List[str]] = None
    dish_types: Optional[List[str]] = None
    diet_labels: Optional[List[str]] = None
    health_labels: Optional[List[str]] = None
    cautions: Optional[List[str]] = None
    
    # Nutritional information
    total_calories: Optional[float] = None
    total_weight_g: Optional[float] = None
    calories_per_serving: Optional[float] = None
    protein_per_serving: Optional[float] = None
    carbs_per_serving: Optional[float] = None
    fat_per_serving: Optional[float] = None
    
    # Instructions and ingredients
    ingredient_lines: Optional[List[str]] = None
    instructions: Optional[str] = None
    
    # Images
    image_url: Optional[HttpUrl] = None
    thumbnail_url: Optional[HttpUrl] = None
    
    # Source
    api_source: SourceTypes = SourceTypes.GENERIC

class RecipeCreate(RecipeBase):
    pass

class RecipeRead(RecipeBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
