
from pydantic import BaseModel, Field, ConfigDict, model_validator
from typing import Optional, List
from datetime import datetime

class MealPlanBase(BaseModel):
    """Base meal plan schema with common fields"""
    meal_id: int
    food_id: Optional[int] = None
    recipe_id: Optional[int] = None
    daily_plan_id: Optional[int] = None
    
    # Quantity information
    quantity_consumed_g: Optional[float] = Field(None, ge=0)
    quantity_consumed_unit: Optional[str] = Field(None, max_length=50)  # Changed to string for unit names
    serving_multiplier: Optional[float] = Field(1.0, ge=0)
    
    # Logged nutritional values
    logged_calories: Optional[float] = Field(None, ge=0)
    logged_protein_g: Optional[float] = Field(None, ge=0)
    logged_carbs_g: Optional[float] = Field(None, ge=0)
    logged_fat_g: Optional[float] = Field(None, ge=0)
    logged_fiber_g: Optional[float] = Field(None, ge=0)
    logged_sugar_g: Optional[float] = Field(None, ge=0)
    logged_sodium_mg: Optional[float] = Field(None, ge=0)
    
    @model_validator(mode='after')
    def validate_food_or_recipe(self):
        """Ensure that either food_id or recipe_id is set, but not both"""
        if self.food_id is not None and self.recipe_id is not None:
            raise ValueError("MealPlan entry cannot have both food_id and recipe_id")
        if self.food_id is None and self.recipe_id is None:
            raise ValueError("MealPlan entry must have either food_id or recipe_id")
        return self

class MealPlanCreate(MealPlanBase):
    """Schema for creating a new meal plan entry"""
    pass

class MealPlanUpdate(BaseModel):
    """Schema for updating a meal plan entry"""
    food_id: Optional[int] = None
    recipe_id: Optional[int] = None
    
    # Quantity information
    quantity_consumed_g: Optional[float] = Field(None, ge=0)
    quantity_consumed_unit: Optional[str] = Field(None, max_length=50)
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
    
    meal: Optional["MealRead"] = None
    food: Optional["FoodList"] = None
    recipe: Optional["RecipeList"] = None

# Schema for recipe ingredients
class RecipeIngredientBase(BaseModel):
    """Base schema for recipe ingredients"""
    recipe_id: int
    food_id: int
    quantity_g: Optional[float] = Field(None, ge=0)
    quantity_unit: Optional[str] = Field(None, max_length=50)
    quantity_amount: Optional[float] = Field(None, ge=0)
    preparation_note: Optional[str] = Field(None, max_length=200)

class RecipeIngredientCreate(RecipeIngredientBase):
    """Schema for creating a recipe ingredient"""
    pass

class RecipeIngredientUpdate(BaseModel):
    """Schema for updating a recipe ingredient"""
    quantity_g: Optional[float] = Field(None, ge=0)
    quantity_unit: Optional[str] = Field(None, max_length=50)
    quantity_amount: Optional[float] = Field(None, ge=0)
    preparation_note: Optional[str] = Field(None, max_length=200)

class RecipeIngredientRead(RecipeIngredientBase):
    """Schema for reading a recipe ingredient"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class RecipeIngredientWithFood(RecipeIngredientRead):
    """Schema for recipe ingredient with food details"""
    from .food_schemas import FoodList
    
    food: Optional["FoodList"] = None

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
