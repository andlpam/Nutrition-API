
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from datetime import datetime
from .enums import TrainingTypes
from .daily_plan_schemas import DailyPlanRead

class NutritionPlanBase(BaseModel):
    """Base nutrition plan schema with common fields"""
    user_id: int
    start_using_date: datetime
    end_using_date: Optional[datetime] = None
    training_type: TrainingTypes
    
    # Target nutritional values
    target_calories: Optional[float] = Field(None, ge=0)
    target_protein_g: Optional[float] = Field(None, ge=0)
    target_carbs_g: Optional[float] = Field(None, ge=0)
    target_fat_g: Optional[float] = Field(None, ge=0)
    
    is_active: bool = Field(True)

class NutritionPlanCreate(NutritionPlanBase):
    """Schema for creating a new nutrition plan"""
    pass

class NutritionPlanUpdate(BaseModel):
    """Schema for updating a nutrition plan"""
    end_using_date: Optional[datetime] = None
    training_type: Optional[TrainingTypes] = None
    
    # Target nutritional values
    target_calories: Optional[float] = Field(None, ge=0)
    target_protein_g: Optional[float] = Field(None, ge=0)
    target_carbs_g: Optional[float] = Field(None, ge=0)
    target_fat_g: Optional[float] = Field(None, ge=0)
    
    is_active: Optional[bool] = None

class NutritionPlanRead(NutritionPlanBase):
    """Schema for reading a nutrition plan"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class NutritionPlanWithDailyPlans(NutritionPlanRead):
    """Schema for nutrition plan with daily plans"""
    daily_plans: List[DailyPlanRead] = []

class NutritionPlanList(BaseModel):
    """Schema for listing nutrition plans"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    user_id: int
    start_using_date: datetime
    end_using_date: Optional[datetime] = None
    training_type: TrainingTypes
    target_calories: Optional[float] = None
    is_active: bool
