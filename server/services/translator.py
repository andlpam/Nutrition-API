"""
The objective of the translator is to ensure that we can pass the code from app schemas to external apis safely
"""
from typing import Dict, Any, List
from server.domain.dietary_profile import DietaryProfile
from ..domain.nutrients_profile import NutrientsProfile
from ..schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest, Profile, Section, Predicate
from ..schemas.fat_secret_schemas.foods import FoodsGetResponseWrapper, FoodsSearchResponseWrapper
from ..schemas.enums import NutrientTag, MealTypeSectionEdamam as MealType
from ..schemas.mappings import UserActivityEdamamMap
from ..schemas.user_schemas import UserParametersInput
from ..db.models import User, Food
from pydantic import ValidationError
class InformationTranslator:
    
    def _add_min_constraints(self, fit_dict : Dict[str,Any], constraints: Dict[str,Any]) -> Dict[str,Any]:
        for key,value in constraints.items():
            fit_dict[key] = {"min": str(value)}
    
    def build_global_fit(self, nutrition_constraints : Dict[str, Any]) -> MealPlanRequest:
        
        fit = {}
        #Macro nutrients
        fit[NutrientTag.ENERGY] = {
            "min" : str(nutrition_constraints["daily_calorie_target"] - nutrition_constraints["daily_calorie_variance"]),
            "max" : str(nutrition_constraints["daily_calorie_target"] + nutrition_constraints["daily_calorie_variance"])
        }
       # fit[NutrientTag.PROTEIN] = {"min" : str(nutrition_constraints["daily_macro_targets"][NutrientTag.PROTEIN]),}
        #fit[NutrientTag.FAT] = {"min" : str(nutrition_constraints["daily_macro_targets"][NutrientTag.FAT]),}
        #fit[NutrientTag.CARBS_DIFF] = {"min" : str(nutrition_constraints["daily_macro_targets"][NutrientTag.CARBS_DIFF]),}
        #Hydration
        #self._add_min_constraints(fit, nutrition_constraints["hydration_requirements"])
        #Micro Nutrients
        #self._add_min_constraints(fit, nutrition_constraints["daily_micro_targets"]["vitamins"])
        #self._add_min_constraints(fit, nutrition_constraints["daily_micro_targets"]["minerals"])
            
        return fit
    
    def _build_plan_sections(self, meals_template : Dict[str,Any]) -> Dict[str,Section]:
        """Builds the nested 'sections' object for the meal plan."""
        sections = {}
        for meal_name, meal_details in meals_template.items():
            section_accept_predicates = []
            nested_sections = {}

            # Logic for complex meals like Lunch/Dinner
            if meal_name not in [MealType.SNACK, MealType.BREAKFAST]:
                for part, part_details in meal_details.items():
                    if part == "meal":
                        section_accept_predicates.append({part: part_details})
                    else: # starter, main, dessert
                        nested_sections[part] = Section(
                            accept=Predicate(root={"any": [{dtype: val} for dtype, val in part_details.items()]})
                        )
            # Logic for simple meals like Breakfast/Snack
            else:
                for constraint, value in meal_details.items():
                    section_accept_predicates.append({constraint: value})

            sections[meal_name] = Section(
                accept=Predicate(root={"any": section_accept_predicates}),
                sections=nested_sections if nested_sections else None
            )
        return sections
        
        
    
    def construct_request_meal_plan(self, dietary_constraints: DietaryProfile, nutrients_constraints: NutrientsProfile, user : UserParametersInput) -> MealPlanRequest:
        """
        Constructs the complete MealPlanRequest object from internal data schemas,
        """
        constraints_for_fit = nutrients_constraints.weekly_nutrition_constraints()
        
        meal_constraints = dietary_constraints.get_meal_type_constraints()
        
        try:
            meals_template = meal_constraints.pop("meals_template")
        except KeyError:
            raise ValueError("The 'meals_template' is missing from dietary constraints.")

        # Build request parts using Pydantic models
        profile = Profile(
            gender=user.sex,
            height=str(user.height_cm),
            weight=str(user.weight_kg),
            age=user.age,
            activity_level=UserActivityEdamamMap[user.activity].value
        )
        
        #ACCEPT LOGIC-----------------------------
        top_level_accept_predicates : List[Dict[str, Any]] = []
        if 'cuisine' in meal_constraints and meal_constraints['cuisine']:
            top_level_accept_predicates.append(
                {"any": [{"cuisine": [c.value for c in meal_constraints.pop('cuisine')]}]}
            )
        
        all_other_constraints = [
            {key: [item.value for item in value] if isinstance(value, list) else value}
            for key, value in meal_constraints.items() if value # Ignora listas vazias como 'diet': []
        ]

        if all_other_constraints:
            top_level_accept_predicates.append({"all": all_other_constraints})
        
        # A lógica final será: (any cuisine) AND (all other constraints)
        final_accept_logic = {"all": top_level_accept_predicates}
            
        #------------------------------------------------------------- 
        fit_dict = self.build_global_fit(constraints_for_fit)
        plan = Section(
            accept=Predicate.model_validate(final_accept_logic),
            fit=fit_dict,
            sections=self._build_plan_sections(meals_template)
        )
        
        try:
            # The final object is created from the Pydantic component models
            meal_planner_obj = MealPlanRequest(
                profile=profile,
                plan=plan,
                size=constraints_for_fit["plan_duration_days"]
            )
            return meal_planner_obj
        
        except ValidationError as e:
            # This validation is now more of a final sanity check
            raise ValueError(f"Invalid meal plan data constructed: {e}")


    def construct_request_food_search(self, food : Food) -> FoodsSearchResponseWrapper:
        pass

    def construct_request_food_get(self, food : Food) -> FoodsGetResponseWrapper:
        pass