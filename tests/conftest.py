import pytest
from src.services.edamam_service import EdamamService
from src.schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest
from src.core.config import get_settings
from pydantic import HttpUrl
from src.db.models import User
from src.schemas.user_schemas import UserParametersInput, UserSex, UserEthnicity, TrainingTypes, UserObjective, Allergens, CautionLabel, DietaryApproach, UserActivity
from src.domain.dietary_constraints import DietaryConstraints
from src.domain.nutrients_constraints import NutrientsConstraints
from src.services.translator import InformationTranslator
from src.services.nutrition_plan_service import NutritionPlanService
from src.schemas.enums import MealTypeSectionEdamam as MealType, NutrientTag
from src.services.fat_secret_service import FatSecretService

@pytest.fixture(scope="session")
def fat_secret_search_exp_simple_example():
  return "Chicken"

@pytest.fixture(scope="session")
def edamam_response_example() -> dict:
    return {
        "status": "OK",
        "selection": [
            {
            "sections": {
                "Breakfast": {
                "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_1",
                "_links": {
                    "self": {
                    "title": "Recipe №1",
                    "href": "https://test-cluster.edamam.com/api/recipes/v2/1?type=public"
                    }
                }
                },
                "Lunch": {
                "sections": {
                    "Starter": {
                    "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_2",
                    "_links": {
                        "self": {
                        "title": "Recipe №2",
                        "href": "https://test-cluster.edamam.com/api/recipes/v2/2?type=public"
                        }
                    }
                    },
                    "Main": {
                    "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_3",
                    "_links": {
                        "self": {
                        "title": "Recipe №3",
                        "href": "https://test-cluster.edamam.com/api/recipes/v2/3?type=public"
                        }
                    }
                    },
                    "Dessert": {
                    "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_4",
                    "_links": {
                        "self": {
                        "title": "Recipe №4",
                        "href": "https://test-cluster.edamam.com/api/recipes/v2/4?type=public"
                        }
                    }
                    }
                }
                },
                "Dinner": {
                "sections": {
                    "Main": {
                    "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_5",
                    "_links": {
                        "self": {
                        "title": "Recipe №5",
                        "href": "https://test-cluster.edamam.com/api/recipes/v2/5?type=public"
                        }
                    }
                    },
                    "Dessert": {
                    "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_6",
                    "_links": {
                        "self": {
                        "title": "Recipe №6",
                        "href": "https://test-cluster.edamam.com/api/recipes/v2/6?type=public"
                        }
                    }
                    }
                }
                }
            }
            },
            {
            "sections": {
                "Breakfast": {
                "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_7",
                "_links": {
                    "self": {
                    "title": "Recipe №7",
                    "href": "https://test-cluster.edamam.com/api/recipes/v2/7?type=public"
                    }
                }
                },
                "Lunch": {
                "sections": {
                    "Starter": {
                    "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_8",
                    "_links": {
                        "self": {
                        "title": "Recipe №8",
                        "href": "https://test-cluster.edamam.com/api/recipes/v2/8?type=public"
                        }
                    }
                    },
                    "Main": {
                    "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_9",
                    "_links": {
                        "self": {
                        "title": "Recipe №9",
                        "href": "https://test-cluster.edamam.com/api/recipes/v2/9?type=public"
                        }
                    }
                    },
                    "Dessert": {
                    "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_10",
                    "_links": {
                        "self": {
                        "title": "Recipe №10",
                        "href": "https://test-cluster.edamam.com/api/recipes/v2/10?type=public"
                        }
                    }
                    }
                }
                },
                "Dinner": {
                "sections": {
                    "Main": {
                    "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_11",
                    "_links": {
                        "self": {
                        "title": "Recipe №11",
                        "href": "https://test-cluster.edamam.com/api/recipes/v2/11?type=public"
                        }
                    }
                    },
                    "Dessert": {
                    "assigned": "http://www.edamam.com/ontologies/edamam.owl#recipe_12",
                    "_links": {
                        "self": {
                        "title": "Recipe №12",
                        "href": "https://test-cluster.edamam.com/api/recipes/v2/12?type=public"
                        }
                    }
                    }
                }
                }
            }
            }
        ]
    }

@pytest.fixture(scope="session")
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

@pytest.fixture(scope="session")
def recipes_uris():
  return ["http://www.edamam.com/ontologies/edamam.owl#recipe_f0ae5c39b8140a2523ebb1f45ebefdf3",
          "http://www.edamam.com/ontologies/edamam.owl#recipe_4e7e04c6eb4245e62e70253ac02f24e5",
          "http://www.edamam.com/ontologies/edamam.owl#recipe_07ec7b12783881260310e343c05b76dd",
          "http://www.edamam.com/ontologies/edamam.owl#recipe_d39619365511f9248f307b498ff8d51c",
          "http://www.edamam.com/ontologies/edamam.owl#recipe_f5c48ac365db454590589b54d8f818f5"]

@pytest.fixture(scope="session")
def build_edamam_service():
    return EdamamService()

@pytest.fixture(scope="session")
def config_settings():
    return get_settings()

@pytest.fixture(scope="session")
def user_parameters() -> UserParametersInput:
    # Create a User instance with test data
    return UserParametersInput(
        sex=UserSex.MALE,
        age=23,
        ethnicity=UserEthnicity.WHITE_EUROPEAN,
        height_cm=175.2,
        weight_kg=70,
        training_type=TrainingTypes.EXPLOSIVE,
        objective=UserObjective.WEIGHT_LOSS,
        living_country="Portugal",
        allergies=[Allergens.PEANUTS, Allergens.SOY],
        intolerances=[CautionLabel.GLUTEN, CautionLabel.SHELLFISH],
        dietary_approach=DietaryApproach.MEDITERRANEAN,
        activity=UserActivity.MODERATE_EXERCISE,
        body_fat_percentage=15.3
    )
    
@pytest.fixture(scope="session")
def dietary_constraints(user_parameters):
    return DietaryConstraints(user_parameters)

@pytest.fixture(scope="session")
def nutrients_constraints(user_parameters):
    return NutrientsConstraints(user_parameters)

@pytest.fixture(scope="session")
def build_information_translator():
    return InformationTranslator()


@pytest.fixture(scope="session")
def built_request(dietary_constraints, nutrients_constraints, user_parameters, build_information_translator):
    return build_information_translator.construct_request_meal_plan(dietary_constraints, nutrients_constraints, user_parameters)

@pytest.fixture(scope="session")
def build_nutrition_plan_service(user_parameters):
    return NutritionPlanService(user_parameters)

@pytest.fixture(scope="session")
def build_fat_secret_service():
  return FatSecretService()
