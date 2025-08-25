
from fastapi import HTTPException, status
from typing import List, Dict, Optional, Any
import asyncio
from datetime import datetime, timedelta

from ..db.models import User, NutritionPlan
from ..domain.nutrients_constraints import NutrientsConstraints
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

    def __init__(self, user: User):
        self.edamam_service = EdamamService()
        self.fat_secret_service = FatSecretService()
        self.translator = InformationTranslator()
        self.user = user
    
    async def create_personalized_meal_plan(self) -> Dict[str, any]:
        """
        Create a complete 7-day personalized meal plan using FilterStartingPlans rules
        and Edamam API integration
        """
        while True:
            try:
                # Initialize the filter with user information
                filter_plans = NutrientsConstraints(self.user)
                
                # Get nutrition constraints based on user profile
                builded_request = self.translator.construct_request_meal_plan(filter_plans)
                
                meal_plan_response = await self.edamam_service.get_meal_planner(builded_request)

                recipes_list_uri = await self.get_recipes_from_meal_planner(meal_plan_response)

                detailed_recipes = self.edamam_service.get_recipes_by_uri(recipes_list_uri)
                
                
                recipe_foods = self.get_foods_from_recipe(detailed_)
                    # Do something with recipe_foods

                #Depois para cada receita pegar nas comidas individualmente e achar as melhores
                
                #Depois quando se achar as melhores criar um esquema em que consiga meter os detalhes de cada comida 
                
                #E depois mandar para a api 
                
                return {
                    "user_profile": self._get_user_summary(self.user),
                }
            except NoMealPlanFoundException as e:
                print(f"⚠️ No meal plan found: {str(e)}. Updating the parameters")
                
                
            except Exception as e:
                raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail=f"Failed to create personalized meal plan: {str(e)}"
                )
    
    async def get_recipes_from_meal_planner(self, meal_planner: MealPlanResponse) -> List[Any]:
        """Extract recipe URIs from meal plan response"""
        # TODO: Implement recipe extraction logic
        return []
    
    async def get_foods_from_recipe(self, recipe):
        """Extract foods from recipe"""
        # TODO: Implement food extraction logic
        pass
      
    async def get_validation_from_fat_secret(
        self,
        meal_plan_response: MealPlanResponse,
        user: User
    ):
        """Validate meal plan using Fat Secret service"""
        pass

    async def close(self):
        """Close the Edamam service client"""
        await self.edamam_service.close_client()
