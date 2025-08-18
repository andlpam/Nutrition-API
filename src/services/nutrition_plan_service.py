
from fastapi import HTTPException, status
from typing import List, Dict, Optional
import asyncio
from datetime import datetime, timedelta

from ..db.models import User, NutriPlan
from ..domain.nutrients_constraints import FilterStartingPlans
from .edamam_service import EdamamService
from .fat_secret_service import FatSecretService
from .translator import InformationTranslator
from ..schemas.edamam_schemas.edamam_request_schemas import (
    MealPlanRequest, Plan, Section, Predicate, Range
)
from ..schemas.edamam_schemas.edamam_response_schemas import MealPlanResponse
from ..schemas.enums import (
    NutrientTag, HealthLabel, DietLabel, MealType, 
    TrainingTypes, UserObjective, MealTypeSectionEdamam
)
from exceptions import NoMealPlanFoundException


class NutritionPlanService:
    """
    Service to manage nutrition plans, integrating FilterStartingPlans rules 
    with Edamam API to create personalized 7-day nutrition plans
    """
    
    def __init__(self):
        self.edamam_service = EdamamService()
        self.fat_secret_service = FatSecretService()
        self.translator = InformationTranslator()
    
    async def create_personalized_meal_plan(self, user: User) -> Dict[str, any]:
        """
        Create a complete 7-day personalized meal plan using FilterStartingPlans rules
        and Edamam API integration
        """
        while True:
            try:
                # Initialize the filter with user information
                filter_plans = FilterStartingPlans(user)
                
                # Get nutrition constraints based on user profile
                constraints = self._get_edamam_compatible_constraints(filter_plans)
                
                # Build Edamam request based on constraints
                meal_plan_request = self._build_edamam_request(user, constraints, filter_plans)
                
                # Get meal plan from Edamam
                meal_plan_response = await self.edamam_service.get_meal_planner(meal_plan_request)
                
                

                """
                Eu tenho que validar todas as receitas dos meals
                """
                
                # Process and structure the response
                structured_plan = self._structure_meal_plan_response(
                    meal_plan_response, constraints, user
                )
                
                return {
                    "user_profile": self._get_user_summary(user),
                    "nutrition_constraints": constraints,
                    "meal_plan": structured_plan,
                    "hydration_plan": filter_plans.hydration_requirements(),
                    "meal_timing_guide": filter_plans.meal_timing_strategy(),
                    "weekly_targets": filter_plans.weekly_nutrition_constraints()
                }
            except NoMealPlanFoundException as e:
                print(f"⚠️ No meal plan found: {str(e)}. Updating the parameters")
                
                
            except Exception as e:
                raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail=f"Failed to create personalized meal plan: {str(e)}"
                )
    
    def _build_edamam_request(self, user: User, constraints: Dict, filter_plans: FilterStartingPlans) -> MealPlanRequest:
        """
        Build Edamam API request based on user profile and nutrition constraints
        """
        # Base health and diet labels based on user profile
        health_labels = self._get_health_labels(user)
        diet_labels = self._get_diet_labels(user)
        
        # Create nutrient ranges for Edamam
        nutrient_fit = {}
        for nutrient_tag, range_values in constraints["nutrient_ranges"].items():
            nutrient_fit[nutrient_tag] = Range(**range_values)
        
        # Build meal sections based on meals per day
        meal_sections = self._build_meal_sections(constraints, filter_plans)
        
        # Create the main plan
        plan = Plan(
            accept=Predicate({
                "all": [
                    {"health": health_labels},
                    {"diet": diet_labels}
                ]
            }),
            fit=nutrient_fit,
            sections=meal_sections,
            exclude=[]
        )
        
        return MealPlanRequest(
            size=constraints["size"],
            plan=plan
        )
    
    def _build_meal_sections(self, constraints: Dict, filter_plans: FilterStartingPlans) -> Dict[str, Section]:
        """
        Build meal sections based on meals per day and timing strategy
        """
        sections = {}
        meals_per_day = constraints["meals_per_day"]
        timing_strategy = constraints["meal_timing"]
        
        # Always include main meals
        main_meals = ["Breakfast", "Lunch", "Dinner"]
        
        for meal in main_meals:
            meal_lower = meal.lower()
            if meal_lower in timing_strategy:
                sections[meal] = Section(
                    accept=Predicate({"meal": [meal]}),
                    fit=self._get_meal_specific_nutrients(meal, constraints, filter_plans)
                )
        
        # Add snacks/additional meals based on frequency
        if meals_per_day > 3:
            additional_meals = meals_per_day - 3
            
            if additional_meals >= 1:
                sections["Mid-Morning Snack"] = Section(
                    accept=Predicate({"dish": ["Snack"]}),
                    fit={NutrientTag.ENERGY: Range(min=150, max=300)}
                )
            
            if additional_meals >= 2:
                sections["Afternoon Snack"] = Section(
                    accept=Predicate({"dish": ["Snack"]}),
                    fit={NutrientTag.ENERGY: Range(min=150, max=300)}
                )
            
            if additional_meals >= 3:
                sections["Evening Snack"] = Section(
                    accept=Predicate({"dish": ["Snack"]}),
                    fit={
                        NutrientTag.ENERGY: Range(min=100, max=200),
                        NutrientTag.PROCNT: Range(min=15)  # Protein-focused evening snack
                    }
                )
        
        return sections
    
    def _get_meal_specific_nutrients(self, meal: str, constraints: Dict, filter_plans: FilterStartingPlans) -> Dict[NutrientTag, Range]:
        """
        Get meal-specific nutrient targets using FilterStartingPlans meal distribution
        """
        total_calories = constraints["nutrient_ranges"][NutrientTag.ENERGY]["min"]
        
        # Get meal distribution from FilterStartingPlans
        meal_distribution = filter_plans.meal_calorie_distribution()
        
        # Map meal names to distribution keys
        meal_key_mapping = {
            "Breakfast": "breakfast",
            "Lunch": "lunch", 
            "Dinner": "dinner"
        }
        
        meal_key = meal_key_mapping.get(meal, "snacks")
        meal_calories = total_calories * meal_distribution.get(meal_key, 0.20)
        
        base_fit = {
            NutrientTag.ENERGY: Range(
                min=int(meal_calories * 0.8),
                max=int(meal_calories * 1.2)
            )
        }
        
        # Meal-specific nutrient emphasis
        if meal == "Breakfast":
            base_fit[NutrientTag.FIBTG] = Range(min=8)  # High fiber breakfast
            base_fit[NutrientTag.PROCNT] = Range(min=20)  # Protein for satiety
        
        elif meal == "Lunch":
            base_fit[NutrientTag.PROCNT] = Range(min=25)  # Main protein meal
            base_fit[NutrientTag.FIBTG] = Range(min=10)
        
        elif meal == "Dinner":
            base_fit[NutrientTag.PROCNT] = Range(min=30)  # High protein for recovery
            base_fit[NutrientTag.FAT] = Range(max=20)  # Lower fat for better sleep
        
        return base_fit
    @classmethod
    def _get_health_labels(self, user: User) -> List[str]:
        """
        Determine appropriate health labels based on user profile
        """
        labels = []
        
        # Basic health-conscious options
        labels.extend(["low-sugar", "no-oil-added"])
        
        # Training-specific health considerations
        if user.training_type == TrainingTypes.ENDURANCE:
            labels.extend(["high-fiber"])
        
        if user.training_type == TrainingTypes.STRENGTH:
            labels.extend(["high-protein"])
        
        # Add any user-specific dietary restrictions here
        # This would be expanded based on user preferences/allergies
        
        return labels
    @classmethod
    def _get_diet_labels(self, user: User) -> List[str]:
        """
        Determine appropriate diet labels based on user profile
        """
        labels = ["balanced"]  # Default balanced diet
        
        # Could be expanded based on user dietary preferences
        # e.g., if user.dietary_preference == "vegetarian": labels.append("vegetarian")
        
        return labels
    #Isto esta mal, preciso de fazer manualmente!!!!!!!!!!!!!!!!!!!!
    def _structure_meal_plan_response(
        self, 
        response: MealPlanResponse, 
        constraints: Dict, 
        user: User
    ) -> Dict[str, any]:
        """
        Structure the Edamam response into a user-friendly format
        """
        structured_plan = {
            "plan_id": f"plan_{user.id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "created_date": datetime.now().isoformat(),
            "plan_duration": "7 days",
            "daily_meals": []
        }
        
        # Process each day's selections
        for day_index, selection in enumerate(response.selection):
            day_plan = {
                "day": day_index + 1,
                "date": (datetime.now() + timedelta(days=day_index)).strftime('%Y-%m-%d'),
                "meals": []
            }
            
            # Process each meal section for the day
            for section in selection.sections:
                if section.assigned:
                    for assigned_meal in section.assigned:
                        meal_info = {
                            "recipe_url": assigned_meal.assigned,
                            "recipe_link": assigned_meal.links.self.href if assigned_meal.links else None,
                            "meal_title": assigned_meal.links.self.title if assigned_meal.links else "Meal"
                        }
                        day_plan["meals"].append(meal_info)
            
            structured_plan["daily_meals"].append(day_plan)
        
        return structured_plan
    
    def _get_user_summary(self, user: User) -> Dict[str, any]:
        """
        Create a summary of user profile for the meal plan
        """
        filter_plans = FilterStartingPlans(user)
        
        return {
            "user_id": user.id,
            "training_type": user.training_type.value if user.training_type else "general",
            "objective": user.objective.value if user.objective else "maintenance",
            "tdee": filter_plans.tdee,
            "recommended_meals_per_day": filter_plans.meals_per_day_frequency(),
            "macro_distribution": filter_plans.daily_macro_distribution()
        }
    
    def _get_edamam_compatible_constraints(self, filter_plans: FilterStartingPlans) -> Dict[str, any]:
        """
        Convert nutrition constraints to Edamam API compatible format
        """
        constraints = filter_plans.weekly_nutrition_constraints()
        
        # Convert to Edamam nutrient tags
        first_fit = {
            NutrientTag.ENERGY: {
                "min": filter_plans.tdee - constraints["daily_calorie_variance"],
                "max": filter_plans.tdee + constraints["daily_calorie_variance"]
            },
            NutrientTag.PROCNT: {
                "min": constraints["daily_macro_targets"]["protein_grams_per_day"] * 0.9,
                "max": constraints["daily_macro_targets"]["protein_grams_per_day"] * 1.1
            },
            NutrientTag.FAT: {
                "min": constraints["daily_macro_targets"]["fat_grams_per_day"] * 0.9,
                "max": constraints["daily_macro_targets"]["fat_grams_per_day"] * 1.1
            },
            NutrientTag.FIBTG: {"min": 25},  # Minimum fiber
            
            NutrientTag.NA: {"max": constraints["hydration_requirements"]["sodium_mg"]},
            NutrientTag.POTASSIUM: {"min": constraints["hydration_requirements"]["potassium_mg"]},
            NutrientTag.CALCIUM: {"min": constraints["hydration_requirements"]["calcium_mg"]},
            NutrientTag.MG: {"min": constraints["hydration_requirements"]["magnesium_mg"]},
            
            NutrientTag.VITA_RAE: {"min" : constraints["daily_macro_targets"]["vitamins"]["vitamin_a"]},
            NutrientTag.VITC: {"min": constraints["daily_macro_targets"]["vitamins"]["vitamin_c"]},
            NutrientTag.VITD: {"min": constraints["daily_macro_targets"]["vitamins"]["vitamin_d"]},
            NutrientTag.TOCPHA: {"min": constraints["daily_macro_targets"]["vitamins"]["vitamin_e"]},
            NutrientTag.VITK1 : {"min": constraints["daily_macro_targets"]["vitamins"]["vitamin_k"]},

            NutrientTag.IRON: {"min": constraints["daily_macro_targets"]["minerals"]["iron"]},
            NutrientTag.ZN: {"min": constraints["daily_macro_targets"]["minerals"]["zinc"]},

            NutrientTag.WATER: {"min": constraints["hydration_requirements"]["daily_water_liters"]}

        }
        
        meals_fit = {
            MealTypeSectionEdamam.BREAKFAST: {
                NutrientTag.ENERGY: {"min": constraints["meal_distribution"]["breakfast"] * constraints["daily_calorie_target"] - constraints["daily_calorie_variance"],
                                     "max": constraints["meal_distribution"]["breakfast"] * constraints["daily_calorie_target"] + constraints["daily_calorie_variance"]},

            },
            MealTypeSectionEdamam.LUNCH: {
                NutrientTag.ENERGY: {"min": constraints["meal_distribution"]["lunch"] * constraints["daily_calorie_target"] - constraints["daily_calorie_variance"],
                                     "max": constraints["meal_distribution"]["lunch"] * constraints["daily_calorie_target"] + constraints["daily_calorie_variance"]},
            },
            MealTypeSectionEdamam.DINNER: {
                NutrientTag.ENERGY: {"min": constraints["meal_distribution"]["dinner"] * constraints["daily_calorie_target"] - constraints["daily_calorie_variance"],
                                     "max": constraints["meal_distribution"]["dinner"] * constraints["daily_calorie_target"] + constraints["daily_calorie_variance"]},
            },
            MealTypeSectionEdamam.SNACKS: {
                NutrientTag.ENERGY: {"min": constraints["meal_distribution"]["snacks"] * constraints["daily_calorie_target"] - constraints["daily_calorie_variance"],
                                     "max": constraints["meal_distribution"]["snacks"] * constraints["daily_calorie_target"] + constraints["daily_calorie_variance"]},
            }
        }
        
        first_accept = {
            
        }
        # Add sport-specific nutrient emphasis
        priority_nutrients = filter_plans.priority_micronutrients_by_sport()
        for nutrient in priority_nutrients:
            if hasattr(NutrientTag, nutrient) and nutrient not in first_fit:
                # Add minimum requirements for priority nutrients
                
                #Aqui vou meter uma sugestao de um chat bot para me meter um minimo e um maximo para o micronutriente fornecido
                #Por enquanto assim esta bom
                first_fit[getattr(NutrientTag, nutrient)] = {"min": 0.1}
        
        return {
            "size": constraints['plan_duration_days'],  # 7-day plan
            "fit": first_fit,
            "meals_fit": meals_fit,
            "variety_rules": constraints["weekly_variety_rules"],
            "meal_timing": constraints["meal_timing"],
            "meal_distribution": filter_plans.meal_calorie_distribution()
        }
    
    async def get_validation_from_fat_secret(
        meal_plan_response: MealPlanResponse,
        user: User
    ):
        pass

    async def close(self):
        """Close the Edamam service client"""
        await self.edamam_service.close_client()
