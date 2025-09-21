
from fastapi import APIRouter, Depends
from ..services.nutrition_plan_service import NutritionPlanService
from ..schemas.user_schemas import UserParametersInput
from ..schemas.nutrition_plan_schemas import NutritionPlanDailyPlans

router = APIRouter(
    prefix="/api/v1/nutrition-plan",
    tags=["Nutrition Plan"]
)

@router.post(path="/generate", response_model=NutritionPlanDailyPlans)
async def generate_nutrition_plan(user_params: UserParametersInput) -> NutritionPlanDailyPlans:
    """Generate a personalized nutrition plan based on user parameters"""
    # TODO: Implement the actual nutrition plan generation logic
    # This is a placeholder implementation
    nutrition_plan_service = NutritionPlanService(user_params)
    nutrition_plan = await nutrition_plan_service.create_personalized_meal_plan()
    return nutrition_plan
