
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from datetime import datetime
from .meal_plan_schemas import MealPlanRead

class DailyPlanBase(BaseModel):
    """Base daily plan schema with common fields"""
    nutrition_plan_id: Optional[int] = None
    plan_date: datetime
    notes: Optional[str] = Field(None, max_length=1000)

class DailyPlanCreate(DailyPlanBase):
    """Schema for creating a new daily plan"""
    pass

class DailyPlanUpdate(BaseModel):
    """Schema for updating a daily plan"""
    nutrition_plan_id: Optional[int] = None
    plan_date: Optional[datetime] = None
    notes: Optional[str] = Field(None, max_length=1000)

class DailyPlanRead(DailyPlanBase):
    """Schema for reading a daily plan"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int

class DailyPlanWithMeals(DailyPlanRead):
    """Schema for daily plan with meals"""
    meals: List[MealPlanRead] = []

class DailyPlanList(BaseModel):
    """Schema for listing daily plans"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    nutrition_plan_id: Optional[int] = None
    plan_date: datetime
    notes: Optional[str] = None
