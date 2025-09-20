from pydantic import BaseModel, Field, ConfigDict, model_validator
from typing import Optional, List, Any
from datetime import datetime
from .enums import MealTypeSectionEdamam as MealType, ModeFromMealPlanToRecipe
from .food_schemas import FoodList
from .edamam_schemas.edamam_response_schemas import Recipe
from .recipe_schemas import RecipeList
class MealPlanBase(BaseModel):
    """Base meal plan schema with common fields"""
    model_config = ConfigDict(from_attributes=True)

    daily_plan_id: Optional[int] = None
    recipe_id: Optional[int] = None
    food_id: Optional[int] = None
    meal_type: Optional[MealType] = None
    meal_date: datetime
    quantity_consumed_g: Optional[float] = Field(None, ge=0)
    quantity_consumed_unit: Optional[str] = Field(None, max_length=50)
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
    """Schema for creating a meal plan entry"""
    pass

class MealPlanUpdate(BaseModel):
    """Schema for updating a meal plan entry"""
    meal_type: Optional[MealType] = None # Forward reference for MealTypes
    meal_date: Optional[datetime] = None
    quantity_consumed_g: Optional[float] = Field(None, ge=0)
    quantity_consumed_unit: Optional[str] = Field(None, max_length=50)
    serving_multiplier: Optional[float] = Field(None, ge=0)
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
    """Schema for meal plan with food/recipe details"""
    food: Optional["FoodList"] = None
    recipe: Optional["RecipeList"] = None

    @classmethod
    @model_validator(mode='before')
    def verify_food_recipe(self, v:Any):
        if isinstance(v,dict):
            food = v.get("food")
            recipe = v.get("recipe")
            if food and recipe is not None:
                raise ValueError("Both food and recipe cannot be present at the same time.")
            elif food and recipe is None:
                raise ValueError("Both cannot be none")
            else:
                return v
            
class ChangeOrGetMealPlanWithRecipe(BaseModel):
    
    model_config = ConfigDict(from_attributes=True, 
                              extra = "ignore",
                              strict=True)
    mode: ModeFromMealPlanToRecipe
    recipe : Optional[Recipe] = None