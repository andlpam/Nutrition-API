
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
   
    
   
    async def get_validation_from_fat_secret(
        meal_plan_response: MealPlanResponse,
        user: User
    ):
        pass

    async def close(self):
        """Close the Edamam service client"""
        await self.edamam_service.close_client()
