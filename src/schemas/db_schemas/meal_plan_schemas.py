from pydantic import ValidationError, BaseModel
from typing import Optional

class MealPlanBase(BaseModel):
    
    quantity_consumed_g : Optional[float]
    quantity_consumed_unit : Optional[int]
    
    logged_calories : Optional[float]
    logged_protein : Optional[float]
    logged_carbs_g : Optional[float]
    logged_fat_g : Optional[float]
    
    daily_plan : Optional["DailyPlan"]
    meal : Optional["Meal"]
    food : Optional["Food"]

class MealPlanCreate(BaseModel):
    
    
    
    