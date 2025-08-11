from uuid import uuid4
from pydantic import BaseModel, Field, AliasChoices, EmailStr, UUID5, ValidationError, ConfigDict, HttpUrl
from typing import Optional, List
from datetime import datetime
from .enums import SourceTypes

class FoodBase(BaseModel):
    """Base food schema with common fields"""
    model_config = ConfigDict(from_attributes=True)

    # Basic information
    name: str = Field(..., max_length=200)
    brand_name: Optional[str] = Field(None, max_length=200)
    food_type: Optional[str] = Field(None, max_length=50)
    food_category: Optional[str] = Field(None, max_length=100)

    # External API identifiers
    edamam_food_id: Optional[str] = Field(None, max_length=100)
    fat_secret_food_id: Optional[str] = Field(None, max_length=50)
    edamam_uri: Optional[str] = Field(None, max_length=300)
    edamam_measure_label: Optional[str] = Field(None, max_length=100)
    edamam_measure_weight: Optional[float] = Field(None, ge=0)

    # Nutritional information per 100g
    calories_per_100g: Optional[float] = Field(None, ge=0)
    protein_per_100g: Optional[float] = Field(None, ge=0)
    carbs_per_100g: Optional[float] = Field(None, ge=0)
    fat_per_100g: Optional[float] = Field(None, ge=0)
    fiber_per_100g: Optional[float] = Field(None, ge=0)
    sugar_per_100g: Optional[float] = Field(None, ge=0)

    # Fat breakdown
    saturated_fat_per_100g: Optional[float] = Field(None, ge=0)
    monounsaturated_fat_per_100g: Optional[float] = Field(None, ge=0)
    polyunsaturated_fat_per_100g: Optional[float] = Field(None, ge=0)
    trans_fat_per_100g: Optional[float] = Field(None, ge=0)

    # Minerals (mg per 100g)
    sodium_per_100g: Optional[float] = Field(None, ge=0)
    potassium_per_100g: Optional[float] = Field(None, ge=0)
    calcium_per_100g: Optional[float] = Field(None, ge=0)
    iron_per_100g: Optional[float] = Field(None, ge=0)
    magnesium_per_100g: Optional[float] = Field(None, ge=0)
    phosphorus_per_100g: Optional[float] = Field(None, ge=0)
    zinc_per_100g: Optional[float] = Field(None, ge=0)

    # Vitamins
    vitamin_a_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_c_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_d_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_e_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_k_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_b6_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_b12_per_100g: Optional[float] = Field(None, ge=0)
    folate_per_100g: Optional[float] = Field(None, ge=0)
    niacin_per_100g: Optional[float] = Field(None, ge=0)
    riboflavin_per_100g: Optional[float] = Field(None, ge=0)
    thiamin_per_100g: Optional[float] = Field(None, ge=0)

    # Additional nutritional data
    cholesterol_per_100g: Optional[float] = Field(None, ge=0)
    caffeine_per_100g: Optional[float] = Field(None, ge=0)

    # Serving information
    serving_size_g: Optional[float] = Field(None, ge=0)
    serving_description: Optional[str] = Field(None, max_length=200)

    # Food properties
    is_cooked: Optional[bool] = Field(False)
    is_liquid: Optional[bool] = Field(False)

    # Labels (stored as JSON strings)
    diet_labels: Optional[str] = Field(None)
    health_labels: Optional[str] = Field(None)
    cautions: Optional[str] = Field(None)

    # Images
    image_url: Optional[HttpUrl] = Field(None)
    thumbnail_url: Optional[HttpUrl] = Field(None)

    # Source
    source: SourceTypes = Field(SourceTypes.GENERIC)

    # Raw API data for debugging
    raw_api_data: Optional[str] = Field(None)

class FoodCreate(FoodBase):
    """Schema for creating a new food item"""
    pass

class FoodUpdate(BaseModel):
    """Schema for updating a food item"""
    name: Optional[str] = Field(None, max_length=200)
    brand_name: Optional[str] = Field(None, max_length=200)
    food_type: Optional[str] = Field(None, max_length=50)
    food_category: Optional[str] = Field(None, max_length=100)

    # Edamam specific fields
    edamam_food_id: Optional[str] = Field(None, max_length=100)
    edamam_uri: Optional[str] = Field(None, max_length=300)
    edamam_measure_label: Optional[str] = Field(None, max_length=100)
    edamam_measure_weight: Optional[float] = Field(None, ge=0)

    # FatSecret specific fields
    fat_secret_food_id: Optional[str] = Field(None, max_length=50)

    # Nutritional information per 100g
    calories_per_100g: Optional[float] = Field(None, ge=0)
    protein_per_100g: Optional[float] = Field(None, ge=0)
    carbs_per_100g: Optional[float] = Field(None, ge=0)
    fat_per_100g: Optional[float] = Field(None, ge=0)
    fiber_per_100g: Optional[float] = Field(None, ge=0)
    sugar_per_100g: Optional[float] = Field(None, ge=0)

    # Fat breakdown
    saturated_fat_per_100g: Optional[float] = Field(None, ge=0)
    monounsaturated_fat_per_100g: Optional[float] = Field(None, ge=0)
    polyunsaturated_fat_per_100g: Optional[float] = Field(None, ge=0)
    trans_fat_per_100g: Optional[float] = Field(None, ge=0)

    # Minerals (mg per 100g)
    sodium_per_100g: Optional[float] = Field(None, ge=0)
    potassium_per_100g: Optional[float] = Field(None, ge=0)
    calcium_per_100g: Optional[float] = Field(None, ge=0)
    iron_per_100g: Optional[float] = Field(None, ge=0)
    magnesium_per_100g: Optional[float] = Field(None, ge=0)
    phosphorus_per_100g: Optional[float] = Field(None, ge=0)
    zinc_per_100g: Optional[float] = Field(None, ge=0)

    # Vitamins
    vitamin_a_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_c_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_d_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_e_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_k_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_b6_per_100g: Optional[float] = Field(None, ge=0)
    vitamin_b12_per_100g: Optional[float] = Field(None, ge=0)
    folate_per_100g: Optional[float] = Field(None, ge=0)
    niacin_per_100g: Optional[float] = Field(None, ge=0)
    riboflavin_per_100g: Optional[float] = Field(None, ge=0)
    thiamin_per_100g: Optional[float] = Field(None, ge=0)

    # Additional nutritional data
    cholesterol_per_100g: Optional[float] = Field(None, ge=0)
    caffeine_per_100g: Optional[float] = Field(None, ge=0)

    # Serving information
    serving_size_g: Optional[float] = Field(None, ge=0)
    serving_description: Optional[str] = Field(None, max_length=200)

    # Food properties
    is_cooked: Optional[bool] = Field(None)
    is_liquid: Optional[bool] = Field(None)

    # Labels (stored as JSON strings)
    diet_labels: Optional[str] = Field(None)
    health_labels: Optional[str] = Field(None)
    cautions: Optional[str] = Field(None)

    # Images
    image_url: Optional[HttpUrl] = Field(None)
    thumbnail_url: Optional[HttpUrl] = Field(None)

    # Source
    source: Optional[SourceTypes] = Field(None)

    # Raw API data for debugging
    raw_api_data: Optional[str] = Field(None)

class FoodRead(FoodBase):
    """Schema for reading a food item"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class FoodList(BaseModel):
    """Schema for listing food items"""
    id: int
    name: str
    brand_name: Optional[str] = None
    calories_per_100g: Optional[float] = None
    protein_per_100g: Optional[float] = None
    carbs_per_100g: Optional[float] = None
    fat_per_100g: Optional[float] = None
    source: SourceTypes
    image_url: Optional[HttpUrl] = None

class FoodWithRecipes(FoodRead):
    """Schema for food with recipes that use it"""
    from .meal_plan_schemas import RecipeIngredientRead
    
    recipe_ingredients: List["RecipeIngredientRead"] = []

class RecipeBase(BaseModel):
    """Base recipe schema with common fields"""
    model_config = ConfigDict(from_attributes=True)

    # Basic information
    name: str = Field(..., max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    source: Optional[str] = Field(None, max_length=200)
    url: Optional[HttpUrl] = Field(None)

    # External API identifiers
    edamam_uri: Optional[str] = Field(None, max_length=300)
    fat_secret_recipe_id: Optional[str] = Field(None, max_length=50)

    # Recipe details
    yield_servings: Optional[int] = Field(None, ge=1)
    total_time_minutes: Optional[float] = Field(None, ge=0)
    prep_time_minutes: Optional[float] = Field(None, ge=0)
    cook_time_minutes: Optional[float] = Field(None, ge=0)

    # Classification
    cuisine_types: Optional[str] = Field(None) # Stored as JSON string
    meal_types: Optional[str] = Field(None) # Stored as JSON string
    dish_types: Optional[str] = Field(None) # Stored as JSON string
    diet_labels: Optional[str] = Field(None) # Stored as JSON string
    health_labels: Optional[str] = Field(None) # Stored as JSON string
    cautions: Optional[str] = Field(None) # Stored as JSON string

    # Nutritional information
    total_calories: Optional[float] = Field(None, ge=0)
    total_weight_g: Optional[float] = Field(None, ge=0)
    calories_per_serving: Optional[float] = Field(None, ge=0)
    protein_per_serving: Optional[float] = Field(None, ge=0)
    carbs_per_serving: Optional[float] = Field(None, ge=0)
    fat_per_serving: Optional[float] = Field(None, ge=0)

    # Instructions and ingredients
    ingredient_lines: Optional[str] = Field(None) # Stored as JSON string
    instructions: Optional[str] = Field(None) # Stored as JSON string

    # Images
    image_url: Optional[HttpUrl] = Field(None)
    thumbnail_url: Optional[HttpUrl] = Field(None)

    # Source
    api_source: SourceTypes = Field(SourceTypes.GENERIC)

    # Raw API data for debugging
    raw_api_data: Optional[str] = Field(None)

class RecipeCreate(RecipeBase):
    """Schema for creating a new recipe"""
    pass

class RecipeRead(RecipeBase):
    """Schema for reading a recipe"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None