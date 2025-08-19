"""
The objective of the translator is to ensure that we can pass the code from app schemas to external apis safely
"""
from domain.dietary_constraints import DietaryConstraints
from ..domain.nutrients_constraints import NutrientsConstraints
from ..schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest, Profile
from ..schemas.fat_secret_schemas.foods import FoodsGetResponseWrapper, FoodsSearchResponseWrapper
from ..db.models import User, Food
from pydantic import ValidationError
class InformationTranslator:
    def __init__(self, user_information : User):
        self.user_information = user_information

    def construct_fit_request_meal_plan(self, dietary_constraints: DietaryConstraints, nutrients_constraints: NutrientsConstraints) -> MealPlanRequest:
        

    def construct_request_meal_plan(self, dietary_constraints: DietaryConstraints, nutrients_constraints: NutrientsConstraints) -> MealPlanRequest:
        profile = {
            "gender":User.sex,
            "height": User.height_cm,
            "weight": User.weight_kg,
            "age": User.age,
            "activity-level": User.activity_level
        }
        try:
            profile_obj = Profile.model_validate(profile)
            
        except ValidationError as e:
            raise ValueError(f"Invalid profile data: {e}")
        accept = {
            
        }


    def construct_request_food_search(self, food : Food) -> FoodsSearchResponseWrapper:


    def construct_request_food_get(self, food : Food) -> FoodsGetResponseWrapper:
