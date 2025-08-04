from uuid import uuid4
from pydantic import  BaseModel, Field, AliasChoices, EmailStr, UUID5, ValidationError,ConfigDict
from typing import Optional, Annotated
from datetime import datetime

class FoodBase(BaseModel):
    config = ConfigDict
    name : str
    brand_name : str
    
    callories_per_100g : Optional[float]
    protein_per_100g : Optional[float]
    carbs_per_100g : Optional[float]
    fat_per_100g : Optional[float]
    serving_size_g : Optional[float]

class FoodCreate(FoodBase):
    pass

class FoodUpdate(BaseModel):
    name : Optional[str]
    brand_name : Optional[str]
    
    callories_per_100g : Optional[float]
    protein_per_100g : Optional[float]
    carbs_per_100g : Optional[float]
    fat_per_100g : Optional[float]
    serving_size_g : Optional[float]
    
class FoodRead(FoodBase):
    pass 




    
    