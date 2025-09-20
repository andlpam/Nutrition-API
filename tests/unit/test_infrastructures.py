import pytest
from server.core.config import get_settings
import asyncio
from server.services.edamam_service import EdamamService
from server.schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest
from pydantic import ValidationError, HttpUrl
from server.schemas.enums import RecipeFieldsEdamam
from ..conftest import meal_plan_request_edamam, recipes_uris, config_settings, build_edamam_service, fat_secret_search_exp_simple_example, build_fat_secret_service, fat_secret_auth_token_request
from server.schemas.fat_secret_schemas.foods import FoodsSearchResponseWrapper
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
   
@pytest.mark.asyncio
async def test_fat_secret_search_food(fat_secret_search_exp_simple_example, build_fat_secret_service):
       try:
            response= await build_fat_secret_service.search_foods(search_expression=fat_secret_search_exp_simple_example)
            assert response
            assert isinstance(response,dict)
            assert "foods_search" in response
            assert "max_results" in response["foods_search"]
            assert "total_results" in response["foods_search"]
            assert "results" in response["foods_search"]
            assert "page_number" in response["foods_search"]
            
            try:
                response_obj = FoodsSearchResponseWrapper.model_validate(response) 
                assert response_obj
                assert response_obj.foods_search.results.food[0] is not None
                assert response_obj.foods_search.results.food[0].food_id is not None
            except ValidationError as e :
                pytest.fail(f"Invalid schema to fat secret response. {e}")
       except Exception as e:
           pytest.fail(f"Couldn't connect to fat secret. {e}")
           
@pytest.mark.asyncio
async def test_auth_token_fat_secret(build_fat_secret_service, fat_secret_auth_token_request):
    print("Testing FatSecretService.get_auth_token...")
    try:
        response = await build_fat_secret_service.get_valid_token(
            grant_type=fat_secret_auth_token_request["grant_type"],
            scope=fat_secret_auth_token_request["scope"]
        )
        print(f"The response is this: {response.model_dump()}")
        assert response is not None
        assert hasattr(response, "access_token")
        assert hasattr(response, "token_type")
        assert hasattr(response, "expires_in")
        print(f"Access Token: {response.access_token}")
    except Exception as e:
        pytest.fail(f"FatSecretService.get_auth_token failed: {e}")

  
@pytest.mark.asyncio
async def test_search_foods(fat_secret_search_exp_simple_example, build_fat_secret_service):
    print("Testing FatSecretService.search_foods...")
    try:
        response = await build_fat_secret_service.search_foods(
            search_expression=fat_secret_search_exp_simple_example,
            max_results=5,
            page_number=1
        )
        print(f"The response is this: {response.model_dump()}")
        assert response is not None
        assert hasattr(response, "foods_search")
        assert hasattr(response.foods_search, "results")
        assert len(response.foods_search.results.food) > 0
        print(f"First Food Item: {response.foods_search.results.food[0].food_name}")
    except Exception as e:
        pytest.fail(f"FatSecretService.search_foods failed: {e}")