import pytest
from src.core.config import get_settings
import asyncio
from src.services.edamam_service import EdamamService
from src.schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest
from pydantic import ValidationError, HttpUrl
from src.schemas.enums import RecipeFieldsEdamam
from ..conftest import meal_plan_request_edamam, recipes_uris, config_settings, build_edamam_service

@pytest.mark.asyncio
async def test_get_meal_planner(config_settings, meal_plan_request_edamam, build_edamam_service):
    try:
        meal_plan = MealPlanRequest.model_validate(meal_plan_request_edamam)
        try:
            response = await build_edamam_service.get_meal_planner(meal_plan)
            assert response is not None
            response_data = response.model_dump_json(by_alias=True)
        
            print(response_data)
        except Exception as e:
            pytest.fail(f"EdamamService.get_meal_planner failed: {e}")
    except ValidationError as e:
        pytest.fail(f"MealPlanRequest validation failed: {e}")

@pytest.mark.asyncio
async def test_get_detailed_recipes(recipes_uris, build_edamam_service):
    try:
        fields_to_get = [
            RecipeFieldsEdamam.LABEL,
            RecipeFieldsEdamam.IMAGE,
            RecipeFieldsEdamam.CALORIES,
            RecipeFieldsEdamam.URI,
            RecipeFieldsEdamam.YIELD,
            RecipeFieldsEdamam.INGREDIENT_LINES
        ]
        response = await build_edamam_service.get_recipes_by_uri(recipes_uris, field=fields_to_get)
        assert response is not None
        assert response.hits is not None
        assert response.from_ is not None
        assert response.to is not None
        assert response.count is not None
        assert response is not None
        assert len(response.hits) > 0 # Verifica se há pelo menos um resultado

# Verifica se o primeiro resultado tem um 'label' que é uma string e não está vazio
        assert response.hits[0].recipe.label is not None
        assert isinstance(response.hits[0].recipe.label, str)
        assert response.hits[0].recipe.label != ""

        # Verifica se as calorias são um número
        assert response.hits[0].recipe.calories is not None
        assert isinstance(response.hits[0].recipe.calories, float)
        response_data = response.model_dump_json(by_alias=True)
        print(response_data)
        
    except Exception as e:
        pytest.fail(f"Couldn't get detailed recipes please try again. {e}") 
  
