import pytest
from tests.unit.test_infrastructures import test_get_detailed_recipes, test_get_meal_planner
import asyncio
from server.schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest
from server.schemas.enums import RecipeFieldsEdamam, ModeFromMealPlanToRecipe
from server.schemas.meal_plan_schemas import ChangeOrGetMealPlanWithRecipe
@pytest.mark.asyncio
async def test_integration_get_meal_recipes(meal_plan_request_edamam, build_nutrition_plan_service):

    try:
        meal_plan_request = MealPlanRequest.model_validate(meal_plan_request_edamam)

        try:
            meal_planner_response = await build_nutrition_plan_service.edamam_service.get_meal_planner(meal_plan_request)
            meal_planner_updated = await build_nutrition_plan_service.get_meal_planner_details(meal_planner_response)
            assert meal_planner_updated
            print(meal_planner_updated)
            
        except Exception as e:
            pytest.fail(f"Integration test failed at getting meal planner: {e}")

    except Exception as e:
        pytest.fail(f"Integration test failed at getting meal planner: {e}")