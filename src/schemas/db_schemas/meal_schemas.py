from pydantic import ValidationError, BaseModel
from typing import Optional
from datetime import datetime

class MealBase(BaseModel):
    
    meal_type : str
    meal_date : Optional[datetime]

class MealCreate(MealBase):
    pass

class MealRead(MealBase):
    pass

class MealUpdate(BaseModel):
    meal_type : Optional[str]
    meal_date : Optional[datetime]
