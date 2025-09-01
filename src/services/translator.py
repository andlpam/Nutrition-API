"""
The objective of the translator is to ensure that we can pass the code from app schemas to external apis safely
"""
from typing import Dict, Any
from src.domain.dietary_constraints import DietaryConstraints
from ..domain.nutrients_constraints import NutrientsConstraints
from ..schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest, Profile
from ..schemas.fat_secret_schemas.foods import FoodsGetResponseWrapper, FoodsSearchResponseWrapper
from ..schemas.enums import NutrientTag, MealTypeSectionEdamam as MealType
from ..schemas.mappings import UserActivityEdamamMap
from ..schemas.user_schemas import UserParametersInput
from ..db.models import User, Food
from pydantic import ValidationError
class InformationTranslator:
    
    def construct_fit_request_meal_plan(self, nutrition_constraints : Dict[str, Any]) -> MealPlanRequest:
        
        base_fit = {
            "fit" : {}
        }
        #Macro nutrients
        base_fit["fit"][NutrientTag.ENERGY] = {
            "min" : str(nutrition_constraints["daily_calorie_target"] - nutrition_constraints["daily_calorie_variance"]),
            "max" : str(nutrition_constraints["daily_calorie_target"] + nutrition_constraints["daily_calorie_variance"])
        }
        base_fit["fit"][NutrientTag.PROTEIN] = {
            "min" : str(nutrition_constraints["daily_macro_targets"][NutrientTag.PROTEIN]),
        }
        base_fit["fit"][NutrientTag.FAT] = {
            "min" : str(nutrition_constraints["daily_macro_targets"][NutrientTag.FAT]),
        }
        base_fit["fit"][NutrientTag.CARBS_DIFF] = {
            "min" : str(nutrition_constraints["daily_macro_targets"][NutrientTag.CARBS_DIFF]),
        }
        #Hydration
        for k,v in nutrition_constraints["hydration_requirements"].items():
            if not isinstance(v, str):
                v = str(v)
            base_fit["fit"][k] = {
                "min": v
            }
        #Micro Nutrients
        for k,v in nutrition_constraints["daily_micro_targets"]["vitamins"].items():
            if not isinstance(v, str):
                v = str(v)
            base_fit["fit"][k] = {
                "min": v
            }
        for k,v in nutrition_constraints["daily_micro_targets"]["minerals"].items():
            if not isinstance(v, str):
                v = str(v)  
            base_fit["fit"][k] = {
                "min": v
            }
        
        return base_fit
    
    def construct_request_meal_plan(self, dietary_constraints: DietaryConstraints, nutrients_constraints: NutrientsConstraints, user : UserParametersInput) -> MealPlanRequest:
        constraints_for_fit = nutrients_constraints.weekly_nutrition_constraints()
        constructed_fit = self.construct_fit_request_meal_plan(constraints_for_fit)
        meal_type_constraints = dietary_constraints.get_meal_type_constraints()
        meals_template = meal_type_constraints.pop("meals_template", ValueError("it doesnt exist meal template in the constraints"))
        
        profile = {
            "gender":user.sex,
            "height": str(user.height_cm),
            "weight": str(user.weight_kg),
            "age": user.age,
            "activity-level": UserActivityEdamamMap[user.activity]
        }

        plan = {
            "accept": {
                "all": []
            },
            "fit" : constructed_fit["fit"],
            "exclude" : [],
            "sections" : {}
        }
        #FIRST ACCEPT
        for k,v in meal_type_constraints.items():
            if isinstance(v, list):
                string_values = [item.value for item in v]
                plan["accept"]["all"].append({k: string_values})
            else:
                plan["accept"]["all"].append({k: v})
        
        for meal_name, meal_details in meals_template.items():
            plan["sections"][meal_name] = {
                "accept": {
                    "all": []
                },
                "fit": {},
                "exclude": [],
                "sections": {}
            }
            if meal_name == MealType.SNACK or meal_name == MealType.BREAKFAST:
                for constraint_type, value in meal_details.items():
                    plan["sections"][meal_name]["accept"]["all"].append({constraint_type: value})
            #put the dish types in breakfast or need to nest into dessert,start,main
            else:
                for meal_part, meal_part_details in meal_details.items():
                    #if it is a part of a meal and not the meal type category
                    if meal_part != "meal":    
                        plan["sections"][meal_name]["sections"][meal_part] = {
                            "accept": {
                                "all": []
                            },
                        }
                        for d_type, value in meal_part_details.items():
                            plan["sections"][meal_name]["sections"][meal_part]["accept"]["all"].append({d_type: value})
                    else:
                        plan["sections"][meal_name]["accept"]["all"].append({meal_part: meal_part_details})
        meal_planner = {
            "profile": profile,
            "plan": plan,
            "size" : constraints_for_fit["plan_duration_days"]
        }

        try:
            meal_planner_obj = MealPlanRequest.model_validate(meal_planner)
            return meal_planner_obj
        
        except ValidationError as e:
            raise ValueError(f"Invalid profile data: {e}")
    


    def construct_request_food_search(self, food : Food) -> FoodsSearchResponseWrapper:
        pass

    def construct_request_food_get(self, food : Food) -> FoodsGetResponseWrapper:
        pass