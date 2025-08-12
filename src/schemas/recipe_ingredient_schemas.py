
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from datetime import datetime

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
