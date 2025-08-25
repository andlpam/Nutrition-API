
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List, TYPE_CHECKING
from datetime import datetime
from .enums import CuisineType, DishType, MealTypeEdamam

if TYPE_CHECKING:
    from .recipe_ingredient_schemas import RecipeIngredientWithFood

class RecipeBase(BaseModel):
    """Base recipe schema with common fields"""
    name: str = Field(..., max_length=200, description="Name of the recipe")
    description: Optional[str] = Field(None, max_length=1000, description="Description of the recipe")
    instructions: Optional[str] = Field(None, description="Cooking instructions")
    prep_time_minutes: Optional[int] = Field(None, ge=0, description="Preparation time in minutes")
    cook_time_minutes: Optional[int] = Field(None, ge=0, description="Cooking time in minutes")
    total_time_minutes: Optional[int] = Field(None, ge=0, description="Total time in minutes")
    servings: Optional[int] = Field(None, ge=1, description="Number of servings")
    difficulty_level: Optional[str] = Field(None, max_length=50, description="Difficulty level")
    cuisine_type: Optional[CuisineType] = Field(None, description="Type of cuisine")
    dish_type: Optional[DishType] = Field(None, description="Type of dish")
    meal_type: Optional[MealTypeEdamam] = Field(None, description="Meal type")
    image_url: Optional[str] = Field(None, max_length=500, description="Recipe image URL")
    source_url: Optional[str] = Field(None, max_length=500, description="Source URL of the recipe")
    author: Optional[str] = Field(None, max_length=100, description="Recipe author")
    
    # Nutritional information per serving
    calories_per_serving: Optional[float] = Field(None, ge=0, description="Calories per serving")
    protein_per_serving_g: Optional[float] = Field(None, ge=0, description="Protein per serving in grams")
    carbs_per_serving_g: Optional[float] = Field(None, ge=0, description="Carbohydrates per serving in grams")
    fat_per_serving_g: Optional[float] = Field(None, ge=0, description="Fat per serving in grams")
    fiber_per_serving_g: Optional[float] = Field(None, ge=0, description="Fiber per serving in grams")
    sugar_per_serving_g: Optional[float] = Field(None, ge=0, description="Sugar per serving in grams")
    sodium_per_serving_mg: Optional[float] = Field(None, ge=0, description="Sodium per serving in mg")
    
    # Tags and labels
    dietary_labels: Optional[List[str]] = Field(None, description="Dietary labels (vegan, vegetarian, etc.)")
    health_labels: Optional[List[str]] = Field(None, description="Health labels (gluten-free, dairy-free, etc.)")
    caution_labels: Optional[List[str]] = Field(None, description="Caution labels for allergens")
    
    is_active: bool = Field(True, description="Whether the recipe is active")

class RecipeCreate(RecipeBase):
    """Schema for creating a new recipe"""
    pass

class RecipeUpdate(BaseModel):
    """Schema for updating a recipe"""
    name: Optional[str] = Field(None, max_length=200, description="Name of the recipe")
    description: Optional[str] = Field(None, max_length=1000, description="Description of the recipe")
    instructions: Optional[str] = Field(None, description="Cooking instructions")
    prep_time_minutes: Optional[int] = Field(None, ge=0, description="Preparation time in minutes")
    cook_time_minutes: Optional[int] = Field(None, ge=0, description="Cooking time in minutes")
    total_time_minutes: Optional[int] = Field(None, ge=0, description="Total time in minutes")
    servings: Optional[int] = Field(None, ge=1, description="Number of servings")
    difficulty_level: Optional[str] = Field(None, max_length=50, description="Difficulty level")
    cuisine_type: Optional[CuisineType] = Field(None, description="Type of cuisine")
    dish_type: Optional[DishType] = Field(None, description="Type of dish")
    meal_type: Optional[MealTypeEdamam] = Field(None, description="Meal type")
    image_url: Optional[str] = Field(None, max_length=500, description="Recipe image URL")
    source_url: Optional[str] = Field(None, max_length=500, description="Source URL of the recipe")
    author: Optional[str] = Field(None, max_length=100, description="Recipe author")
    
    # Nutritional information per serving
    calories_per_serving: Optional[float] = Field(None, ge=0, description="Calories per serving")
    protein_per_serving_g: Optional[float] = Field(None, ge=0, description="Protein per serving in grams")
    carbs_per_serving_g: Optional[float] = Field(None, ge=0, description="Carbohydrates per serving in grams")
    fat_per_serving_g: Optional[float] = Field(None, ge=0, description="Fat per serving in grams")
    fiber_per_serving_g: Optional[float] = Field(None, ge=0, description="Fiber per serving in grams")
    sugar_per_serving_g: Optional[float] = Field(None, ge=0, description="Sugar per serving in grams")
    sodium_per_serving_mg: Optional[float] = Field(None, ge=0, description="Sodium per serving in mg")
    
    # Tags and labels
    dietary_labels: Optional[List[str]] = Field(None, description="Dietary labels (vegan, vegetarian, etc.)")
    health_labels: Optional[List[str]] = Field(None, description="Health labels (gluten-free, dairy-free, etc.)")
    caution_labels: Optional[List[str]] = Field(None, description="Caution labels for allergens")
    
    is_active: Optional[bool] = Field(None, description="Whether the recipe is active")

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
    description: Optional[str] = None
    total_time_minutes: Optional[int] = None
    servings: Optional[int] = None
    difficulty_level: Optional[str] = None
    cuisine_type: Optional[CuisineType] = None
    dish_type: Optional[DishType] = None
    meal_type: Optional[MealTypeEdamam] = None
    calories_per_serving: Optional[float] = None
    is_active: bool
    created_at: datetime

class RecipeWithIngredientsDetails(RecipeRead):
    """Schema for recipe with detailed ingredients"""
    ingredients: List["RecipeIngredientWithFood"] = []
