
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime

class MealPlanBase(BaseModel):
    """Base meal plan schema with common fields"""
    meal_id: int
    food_id: Optional[int] = None
    recipe_id: Optional[int] = None
    daily_plan_id: Optional[int] = None
    
    # Quantity information
    quantity_consumed_g: Optional[float] = Field(None, ge=0)
    quantity_consumed_unit: Optional[int] = Field(None, ge=0)
    serving_multiplier: Optional[float] = Field(1.0, ge=0)
    
    # Logged nutritional values
    logged_calories: Optional[float] = Field(None, ge=0)
    logged_protein_g: Optional[float] = Field(None, ge=0)
    logged_carbs_g: Optional[float] = Field(None, ge=0)
    logged_fat_g: Optional[float] = Field(None, ge=0)
    logged_fiber_g: Optional[float] = Field(None, ge=0)
    logged_sugar_g: Optional[float] = Field(None, ge=0)
    logged_sodium_mg: Optional[float] = Field(None, ge=0)

class MealPlanCreate(MealPlanBase):
    """Schema for creating a new meal plan entry"""
    pass

class MealPlanUpdate(BaseModel):
    """Schema for updating a meal plan entry"""
    food_id: Optional[int] = None
    recipe_id: Optional[int] = None
    
    # Quantity information
    quantity_consumed_g: Optional[float] = Field(None, ge=0)
    quantity_consumed_unit: Optional[int] = Field(None, ge=0)
    serving_multiplier: Optional[float] = Field(None, ge=0)
    
    # Logged nutritional values
    logged_calories: Optional[float] = Field(None, ge=0)
    logged_protein_g: Optional[float] = Field(None, ge=0)
    logged_carbs_g: Optional[float] = Field(None, ge=0)
    logged_fat_g: Optional[float] = Field(None, ge=0)
    logged_fiber_g: Optional[float] = Field(None, ge=0)
    logged_sugar_g: Optional[float] = Field(None, ge=0)
    logged_sodium_mg: Optional[float] = Field(None, ge=0)

class MealPlanRead(MealPlanBase):
    """Schema for reading a meal plan entry"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class MealPlanWithDetails(MealPlanRead):
    """Schema for meal plan with related food/recipe details"""
    from .food_schemas import FoodList
    from .recipe_schemas import RecipeList
    from .meal_schemas import MealRead
    
    meal: Optional[MealRead] = None
    food: Optional[FoodList] = None
    recipe: Optional[RecipeList] = None
