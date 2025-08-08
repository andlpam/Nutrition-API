
from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
from .enums import MealTypes

class MealBase(BaseModel):
    """Base meal schema with common fields"""
    meal_type: MealTypes
    meal_date: datetime

class MealCreate(MealBase):
    """Schema for creating a new meal"""
    pass

class MealUpdate(BaseModel):
    """Schema for updating a meal"""
    meal_type: Optional[MealTypes] = None
    meal_date: Optional[datetime] = None

class MealRead(MealBase):
    """Schema for reading a meal"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class MealList(BaseModel):
    """Schema for listing meals"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    meal_type: MealTypes
    meal_date: datetime
