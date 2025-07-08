from pydantic import ValidationError, BaseModel
from typing import Optional, List
from datetime import datetime


class UserBase(BaseModel):
    
    name : str
    brand_name : str
    
    callories_per_100g : Optional[float]
    protein_per_100g : Optional[float]
    carbs_per_100g : Optional[float]
    fat_per_100g : Optional[float]
    serving_size_g : Optional[float]
    
    #nao sei se faz sentido eles verem a source disto, acho que nao

    
     
    