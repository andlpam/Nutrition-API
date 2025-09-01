import pytest
from src.core.config import get_settings
import asyncio
from src.services.edamam_service import EdamamService
from src.schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest
from pydantic import ValidationError
@pytest.fixture(scope="module")
def config_settings():
    return get_settings()

@pytest.fixture(scope="module")
def meal_plan_request_edamam():
    return {
  "size": 7,
  "plan": {
    "accept": {
      "all": [
        {
          "health": [
            "SOY_FREE",
            "FISH_FREE",
            "MEDITERRANEAN"
          ]
        }
      ]
    },
    "fit": {
      "ENERC_KCAL": {
        "min": 1000,
        "max": 2000
      },
      "SUGAR.added": {
        "max": 20
      }
    },
    "exclude": [
      "http://www.edamam.com/ontologies/edamam.owl#recipe_x",
      "http://www.edamam.com/ontologies/edamam.owl#recipe_y",
      "http://www.edamam.com/ontologies/edamam.owl#recipe_z"
    ],
    "sections": {
      "Breakfast": {
        "accept": {
          "all": [
            {
              "dish": [
                "drinks",
                "egg",
                "biscuits and cookies",
                "bread",
                "pancake",
                "cereals"
              ]
            },
            {
              "meal": [
                "breakfast"
              ]
            }
          ]
        },
        "fit": {
          "ENERC_KCAL": {
            "min": 100,
            "max": 600
          }
        }
      },
      "Lunch": {
        "accept": {
          "all": [
            {
              "dish": [
                "main course",
                "pasta",
                "egg",
                "salad",
                "soup",
                "sandwiches",
                "pizza",
                "seafood"
              ]
            },
            {
              "meal": [
                "lunch/dinner"
              ]
            }
          ]
        },
        "fit": {
          "ENERC_KCAL": {
            "min": 300,
            "max": 900
          }
        }
      },
      "Dinner": {
        "accept": {
          "all": [
            {
              "dish": [
                "seafood",
                "egg",
                "salad",
                "pizza",
                "pasta",
                "main course"
              ]
            },
            {
              "meal": [
                "lunch/dinner"
              ]
            }
          ]
        },
        "fit": {
          "ENERC_KCAL": {
            "min": 200,
            "max": 900
          }
        }
      }
    }
  }
}
    
    
@pytest.mark.asyncio
async def test_edamam_service(config_settings, meal_plan_request_edamam):
    edamam_service = EdamamService()
    try:
        meal_plan = MealPlanRequest.model_validate(meal_plan_request_edamam)
        try:
            response = await edamam_service.get_meal_planner(meal_plan)
            assert response is not None
        except Exception as e:
            pytest.fail(f"EdamamService.get_meal_planner failed: {e}")
    except ValidationError as e:
        pytest.fail(f"MealPlanRequest validation failed: {e}")
        
    