from pydantic import BaseModel, Field, PositiveInt, ConfigDict, PositiveFloat
from typing import Optional, List, Annotated 
from datetime import datetime
from enums import UserSex, UserActivity, UserEthnicity, UserObjective

class UserParametersInput(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True
    )
    sex : UserSex
    age : PositiveInt
    height : Annotated[PositiveFloat, Field(lt=2.60)]
    weight : Annotated[PositiveFloat, Field(lt=635.5)]
    ethnicity : UserEthnicity
    activity : UserActivity
    objective : UserObjective
    body_fat_percentage: Annotated[Optional[PositiveFloat], Field(gt=0, lt=100, default=None, alias="bodyFatPercentage")] = None

    
     
    