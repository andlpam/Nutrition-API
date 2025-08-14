"""
The objective of the translator is to ensure that we can pass the code from app schemas to external apis safely
"""
from ..schemas.nutrition_plan_schemas import NutritionPlanWithDailyPlans
from ..schemas.fat_secret_schemas.recipes import RecipesSearchResponse
class InformationTranslator:
    """Class to handle translation of information schemas"""
    """
    Three 4 main information structures:
    1. Edamam response api
    2. DataBase schema
    3. FatSecret response api (need to destructure the data)
    4.
    """
    def __init__(self, from_schema=None, to_schema=None):
        self.from_schema = from_schema
        self.to_schema = to_schema

        
    def to_fat_secret_api(data: NutritionPlanWithDailyPlans) -> RecipesSearchResponse:
        