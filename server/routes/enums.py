from fastapi import APIRouter
from ..schemas.enums import UserEthnicity, UserSex, UserActivity, Allergens, TrainingTypes, UserObjective, CautionLabel, DietaryApproach
from typing import Dict, Union
router = APIRouter(
    prefix="/api/v1/enums",
    tags=["Enums"]
)

@router.get("/", summary="Get all enum values")
async def get_all_enums():
    
    return{
        "UserSex": {item.name:item.value for item in UserSex},
        "UserEthnicity": {item.name:item.value for item in UserEthnicity},
        "UserActivity": {item.name:item.value for item in UserActivity},
        "Allergens": {item.name:item.value for item in Allergens},
        "TrainingTypes": {item.name:item.value for item in TrainingTypes},
        "UserObjective": {item.name:item.value for item in UserObjective},
        "CautionLabel": {item.name:item.value for item in CautionLabel},
        "DietaryApproach": {item.name:item.value for item in DietaryApproach},
    }