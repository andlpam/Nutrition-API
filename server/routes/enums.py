from fastapi import APIRouter
from ..schemas.enums import (
    UserEthnicity
    , UserSex, UserActivity, 
    Allergens, TrainingTypes, UserObjective, 
    CautionLabel, DietaryApproach,
    CuisineType, DishType, MealTypeSectionEdamam, 
    MealTypeEdamam, ImageSizesEdamam, 
    ImageMeasurementsEdamam, NutrientTag, ResponseStatusEdamam,
    Co2EmissionsEdamam, LabelsForPreferencesOrDislikes, LabelsForAllergens
    , LabelsForIntolerances, DietLabel, FoodTypeFatSecret)

router = APIRouter()

@router.get("/get", summary="Get all enum values")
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
        "CuisineType" : {item.name:item.value for item in CuisineType},
        "DishType" : {item.name:item.value for item in DishType},
        "MealSection" : {item.name:item.value for item in MealTypeSectionEdamam},
        "MealType" : {item.name:item.value for item in MealTypeEdamam},
        "ImageSizes" : {item.name:item.value for item in ImageSizesEdamam},
        "ImageMeasurements" : {item.name:item.value for item in ImageMeasurementsEdamam},
        "NutrientTag" : {item.name:item.value for item in NutrientTag},
        "ResponseStatus" : {item.name:item.value for item in ResponseStatusEdamam},
        "Co2Emissions" : {item.name:item.value for item in Co2EmissionsEdamam},
        "LabelsForPreferencesOrDislikes" : {item.name:item.value for item in LabelsForPreferencesOrDislikes},
        "LabelsForAllergens" : {item.name:item.value for item in LabelsForAllergens},
        "LabelsForIntolerances" : {item.name:item.value for item in LabelsForIntolerances},
        "DietLabel" : {item.name:item.value for item in DietLabel},
        "FoodType": {item.name:item.value for item in FoodTypeFatSecret},
    }