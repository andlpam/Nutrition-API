import pytest
from tests.unit.test_infrastructures import test_get_detailed_recipes, test_get_meal_planner
import asyncio
from src.schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest
from src.schemas.enums import RecipeFieldsEdamam
@pytest.mark.asyncio
async def test_integration_get_meal_recipes(meal_plan_request_edamam, build_nutrition_plan_service):

    try:
        meal_plan = MealPlanRequest.model_validate(meal_plan_request_edamam)

        try:
            meal_plan_response = await build_nutrition_plan_service.edamam_service.get_meal_planner(meal_plan)
            assert meal_plan_response is not None
            uris = build_nutrition_plan_service.get_recipes_from_meal_planner(meal_plan_response)
            print(uris)
            assert uris is not None
            assert len(uris) > 0   # Assuming a maximum of 3 meals per day for 7 days
            fields_to_get = [
            RecipeFieldsEdamam.LABEL,
            RecipeFieldsEdamam.IMAGE,
            RecipeFieldsEdamam.CALORIES,
            RecipeFieldsEdamam.URI,
            RecipeFieldsEdamam.YIELD,
            RecipeFieldsEdamam.INGREDIENT_LINES
        ]
            
            #Test without fields
            detailed_recipes = await build_nutrition_plan_service.edamam_service.get_recipes_by_uri(uris, field=fields_to_get)
            assert detailed_recipes is not None
            assert detailed_recipes.hits is not None
            assert detailed_recipes.from_ is not None
            assert detailed_recipes.to is not None
            assert detailed_recipes.count is not None
            assert detailed_recipes is not None
            assert len(detailed_recipes.hits) > 0 # Verifica se há pelo menos um resultado

    # Verifica se o primeiro resultado tem um 'label' que é uma string e não está vazio
            assert detailed_recipes.hits[0].recipe.label is not None
            assert isinstance(detailed_recipes.hits[0].recipe.label, str)
            assert detailed_recipes.hits[0].recipe.label != ""

            # Verifica se as calorias são um número
            assert detailed_recipes.hits[0].recipe.calories is not None
            assert isinstance(detailed_recipes.hits[0].recipe.calories, float)
            response_data = detailed_recipes.model_dump_json(by_alias=True)
            print(response_data)
            
        except Exception as e:
            pytest.fail(f"Integration test failed at getting meal planner: {e}")

    except Exception as e:
        pytest.fail(f"Integration test failed at getting meal planner: {e}")