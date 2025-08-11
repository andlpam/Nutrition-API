
from pydantic import BaseModel, Field, ConfigDict, HttpUrl
from typing import Optional, List
from datetime import datetime
from .enums import SourceTypes

class RecipeBase(BaseModel):
    """Base recipe schema with common fields"""
    name: str = Field(..., max_length=200)
    description: Optional[str] = Field(None)
    
    # External API identifiers
    edamam_uri: Optional[str] = Field(None, max_length=300)
    fat_secret_recipe_id: Optional[str] = Field(None, max_length=50)
    
    # Recipe details
    source: Optional[str] = Field(None, max_length=200)
    url: Optional[HttpUrl] = Field(None)
    yield_servings: Optional[int] = Field(None, ge=1)
    total_time_minutes: Optional[float] = Field(None, ge=0)
    prep_time_minutes: Optional[float] = Field(None, ge=0)
    cook_time_minutes: Optional[float] = Field(None, ge=0)
    
    # Classification (stored as JSON strings)
    cuisine_types: Optional[str] = Field(None)
    meal_types: Optional[str] = Field(None)
    dish_types: Optional[str] = Field(None)
    diet_labels: Optional[str] = Field(None)
    health_labels: Optional[str] = Field(None)
    cautions: Optional[str] = Field(None)
    
    # Nutritional information
    total_calories: Optional[float] = Field(None, ge=0)
    total_weight_g: Optional[float] = Field(None, ge=0)
    
    # Per serving nutritional information
    calories_per_serving: Optional[float] = Field(None, ge=0)
    protein_per_serving: Optional[float] = Field(None, ge=0)
    carbs_per_serving: Optional[float] = Field(None, ge=0)
    fat_per_serving: Optional[float] = Field(None, ge=0)
    fiber_per_serving: Optional[float] = Field(None, ge=0)
    sugar_per_serving: Optional[float] = Field(None, ge=0)
    sodium_per_serving: Optional[float] = Field(None, ge=0)
    
    # Instructions and ingredients
    ingredient_lines: Optional[str] = Field(None)
    instructions: Optional[str] = Field(None)
    
    # Images
    image_url: Optional[HttpUrl] = Field(None)
    thumbnail_url: Optional[HttpUrl] = Field(None)
    
    # Source tracking
    api_source: SourceTypes = Field(SourceTypes.GENERIC)
    
    # API response data
    raw_api_data: Optional[str] = Field(None)

class RecipeCreate(RecipeBase):
    """Schema for creating a new recipe"""
    pass

class RecipeUpdate(BaseModel):
    """Schema for updating a recipe"""
    name: Optional[str] = Field(None, max_length=200)
    description: Optional[str] = Field(None)
    source: Optional[str] = Field(None, max_length=200)
    url: Optional[HttpUrl] = Field(None)
    yield_servings: Optional[int] = Field(None, ge=1)
    total_time_minutes: Optional[float] = Field(None, ge=0)
    prep_time_minutes: Optional[float] = Field(None, ge=0)
    cook_time_minutes: Optional[float] = Field(None, ge=0)
    
    # Per serving nutritional information
    calories_per_serving: Optional[float] = Field(None, ge=0)
    protein_per_serving: Optional[float] = Field(None, ge=0)
    carbs_per_serving: Optional[float] = Field(None, ge=0)
    fat_per_serving: Optional[float] = Field(None, ge=0)
    fiber_per_serving: Optional[float] = Field(None, ge=0)
    sugar_per_serving: Optional[float] = Field(None, ge=0)
    sodium_per_serving: Optional[float] = Field(None, ge=0)
    
    # Instructions and ingredients
    ingredient_lines: Optional[str] = Field(None)
    instructions: Optional[str] = Field(None)
    
    # Images
    image_url: Optional[HttpUrl] = Field(None)
    thumbnail_url: Optional[HttpUrl] = Field(None)

class RecipeRead(RecipeBase):
    """Schema for reading a recipe"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class RecipeList(BaseModel):
    """Schema for listing recipes"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    name: str
    yield_servings: Optional[int] = None
    calories_per_serving: Optional[float] = None
    total_time_minutes: Optional[float] = None
    api_source: SourceTypes
    image_url: Optional[HttpUrl] = None

class RecipeWithIngredients(RecipeRead):
    """Schema for recipe with ingredients"""
    from .meal_plan_schemas import RecipeIngredientWithFood
    
    recipe_ingredients: List["RecipeIngredientWithFood"] = []
