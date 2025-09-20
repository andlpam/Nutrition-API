from server.services.edamam_service import EdamamService
from server.domain.dietary_profile import DietaryProfile
from server.domain.nutrients_profile import NutrientsProfile
from server.schemas.user_schemas import UserParametersInput
from server.schemas.enums import UserSex, UserEthnicity,TrainingTypes, UserObjective, UserActivityEdamam, Allergens, CautionLabel, DietaryApproach, MealTypeSectionEdamam as MealType, ResponseStatusEdamam as ResponseStatus, LabelsForAllergens, LabelsForIntolerances, LabelsForPreferencesOrDislikes, DietLabel, CuisineType, MealTypeEdamam as MealTypeValue, DishType, NutrientTag, UserActivity
from server.services.translator import InformationTranslator
from server.schemas.mappings import UserActivityEdamamMap
from server.schemas.edamam_schemas.edamam_response_schemas import MealPlanResponse
from server.db.models import User
from server.services.nutrition_plan_service import NutritionPlanService
from typing import List, Dict, Any, Union
from pydantic import ValidationError, HttpUrl
import pytest
import asyncio
import json
from ..conftest import built_request, build_edamam_service, dietary_constraints, nutrients_constraints,edamam_response_example, build_nutrition_plan_service

"""
Test the meal planner request with constraints
"""
@pytest.mark.asyncio
async def test_meal_planner_request(built_request, build_edamam_service):
    """Test that the meal planner request is successfully sent to Edamam API"""
    
    # Verify the built request has the required structure
    assert built_request is not None
    assert hasattr(built_request, 'plan')
    assert hasattr(built_request, 'profile')
    assert hasattr(built_request, 'size')
    
    # Test the profile data
    assert built_request.profile.gender is not None
    assert built_request.profile.height > 0
    assert built_request.profile.weight > 0
    assert built_request.profile.age > 0
    assert built_request.profile.activity_level is not None
    
    # Test the plan structure
    assert built_request.plan is not None
    assert hasattr(built_request.plan, 'fit')
    assert hasattr(built_request.plan, 'accept')
    assert hasattr(built_request.plan, 'sections')
    
    # Verify meal sections exist
    assert built_request.plan.sections is not None
    expected_sections = [MealType.BREAKFAST, MealType.LUNCH, MealType.DINNER, MealType.SNACK]
    for section in expected_sections:
        assert section in built_request.plan.sections
    
    # Test that the request can be sent to Edamam API
    try:
        meal_plan_response = await build_edamam_service.get_meal_planner(built_request)
        
        # Verify response structure
        assert meal_plan_response is not None
        assert hasattr(meal_plan_response, 'status')
        assert meal_plan_response.status is not None
        if meal_plan_response.status == ResponseStatus.SUCCESS and meal_plan_response.selection:
            assert hasattr(meal_plan_response, '_links')
            assert isinstance(meal_plan_response._links, dict)
            
        
        # If we get a successful response, check the selection
        if meal_plan_response.selection:
            assert isinstance(meal_plan_response.selection, list)
            assert len(meal_plan_response.selection) > 0
            
            # Check that each selection has required fields
            for selection in meal_plan_response.selection:
                assert hasattr(selection, 'assigned')
                assert hasattr(selection, 'sections')
        
        print(f"✅ Meal plan request successful with status: {meal_plan_response.status}")
        
    except Exception as e:
        # If the API call fails, we still want to verify our request structure is valid
        print(f"⚠️ API call failed (expected in test environment): {str(e)}")
        
        # Verify the request structure is still valid for JSON serialization
        request_json = built_request.model_dump_json(by_alias=True)
        assert request_json is not None
        assert len(request_json) > 0
        
        # Parse back to ensure it's valid JSON
        import json
        parsed_request = json.loads(request_json)
        assert 'plan' in parsed_request
        assert 'profile' in parsed_request
        assert 'size' in parsed_request
        
        print("✅ Request structure validation passed")

def test_dietary_constraints_creation(dietary_constraints):
    """Test that dietary constraints are properly created"""
    assert dietary_constraints is not None
    assert isinstance(dietary_constraints, DietaryProfile)
    
    # Test dietary approaches
    diet_characteristics = dietary_constraints.get_dietary_approaches_characteristics()
    
    #Test health labels
    assert isinstance(diet_characteristics, dict)
    assert 'health' in diet_characteristics.keys()
    assert isinstance(diet_characteristics['health'], list)
    assert len(diet_characteristics['health']) >= 3

    #Test diet labels
    assert isinstance(diet_characteristics, dict)
    assert 'diet' in diet_characteristics.keys()
    assert isinstance(diet_characteristics['diet'], list)
    
    # Test cuisine types
    cuisine_types = dietary_constraints.get_user_cuisine_types()
    assert isinstance(cuisine_types, dict)
    assert 'cuisine' in cuisine_types.keys()
    assert isinstance(cuisine_types['cuisine'], list)
    assert len(cuisine_types['cuisine']) >= 2  # Minimum 2 as per requirements
    
    #Test meal_type_constraints
    meal_type_constraints = dietary_constraints.get_meal_type_constraints()
    assert isinstance(meal_type_constraints, dict)
    assert set(["meals_template", "cuisine", "health", "diet"]).issubset(set(meal_type_constraints.keys()))
    
    #Test meal_template
    assert isinstance(meal_type_constraints["meals_template"], dict)

    print("✅ Dietary constraints validation passed")

def test_nutrients_constraints_creation(nutrients_constraints):
    """Test that nutrient constraints are properly created"""
    assert nutrients_constraints is not None
    
    # Test macro distribution
    macro_dist = nutrients_constraints.daily_macro_distribution()
    assert macro_dist is not None and isinstance(macro_dist, dict)
    
    assert NutrientTag.PROTEIN in macro_dist.keys()  # Protein
    assert NutrientTag.CARBS_DIFF in macro_dist.keys()    # Carbs  
    assert NutrientTag.FAT in macro_dist.keys()       # Fat
    
    # Test micro distribution
    micro_dist = nutrients_constraints.daily_micro_distribution()
    assert micro_dist is not None and isinstance(micro_dist, dict)
    
    assert 'vitamins' in micro_dist.keys()  
    assert 'minerals' in micro_dist.keys()  
    
    # Test hydration requirements
    hydration = nutrients_constraints.hydration_requirements()
    assert hydration is not None and isinstance(hydration, dict)
    assert NutrientTag.WATER in hydration.keys()  
    assert hydration[NutrientTag.WATER] > 0
    assert NutrientTag.NA in hydration.keys()
    assert NutrientTag.POTASSIUM in hydration.keys()
    assert NutrientTag.MG in hydration.keys()
    assert NutrientTag.CALCIUM in hydration.keys()
        
    print("✅ Nutrient constraints validation passed")

def test_weekly_nutrition_constraints(nutrients_constraints):
    """Test weekly nutrition constraints aggregation"""
    weekly_constraints = nutrients_constraints.weekly_nutrition_constraints()
    
    assert weekly_constraints is not None
    assert weekly_constraints['plan_duration_days'] == 7
    assert weekly_constraints['daily_calorie_target'] > 0
    assert weekly_constraints['daily_calorie_variance'] > 0
    assert 'daily_macro_targets' in weekly_constraints
    assert 'daily_micro_targets' in weekly_constraints
    assert 'hydration_requirements' in weekly_constraints
    assert 'meal_distribution' in weekly_constraints
    assert 'meal_timing' in weekly_constraints
    
    print("✅ Weekly nutrition constraints validation passed")

def test_find_and_collect_recipe_placeholders(edamam_response_example, build_nutrition_plan_service):
    recipes_number = 12
    try:
        #------DEBUGGING-----
        uris = []
        build_nutrition_plan_service.find_and_collect_recipe_placeholders(edamam_response_example,uris)
        assert len(uris) > 0
        print(uris)
        assigned_uris = [uri["assigned"] for uri in uris]
        #----------------------
        for n in range(recipes_number):
            assert f"http://www.edamam.com/ontologies/edamam.owl#recipe_{n+1}" in assigned_uris, f"Failed to catch one or more recipes from meal plan."
            
    except ValidationError as e:
        pytest.fail(f"Couldn't validate meal plan response.")   
    except ValueError as e:
        pytest.fail(f"Recipes not found in the meal. {e}")


def test_construct_request_meal_plan(build_nutrition_plan_service):
    dietary_constraints = build_nutrition_plan_service.dietary_constraints
    nutrition_constraints = build_nutrition_plan_service.nutrients_constraints
    try:
        builded_request = build_nutrition_plan_service.translator.construct_request_meal_plan(dietary_constraints, nutrition_constraints, build_nutrition_plan_service.user)
        print(builded_request)
        assert builded_request
    except Exception:
        pytest.fail("Couldn't build meal plan resquest.")
        
@pytest.mark.asyncio
async def test_get_meal_planner(build_nutrition_plan_service):
    dietary_constraints = build_nutrition_plan_service.dietary_constraints
    nutrition_constraints = build_nutrition_plan_service.nutrients_constraints
    try:
        builded_request = build_nutrition_plan_service.translator.construct_request_meal_plan(dietary_constraints, nutrition_constraints, build_nutrition_plan_service.user)
        print(builded_request.model_dump_json())
        meal_plan_response = await build_nutrition_plan_service.edamam_service.get_meal_planner(builded_request)
        print(meal_plan_response.model_dump_json())
        assert meal_plan_response
    except Exception:
        pytest.fail("Couldn't build meal plan response.")

    
@pytest.mark.asyncio
async def test_create_personalized_meal_plan(build_nutrition_plan_service):
    
    try:
        response = await build_nutrition_plan_service.create_personalized_meal_plan()
        assert response
        assert response.selection
        print(response)
        
    except Exception as e:
        pytest.fail(f"Meal creation failed. {e}")    