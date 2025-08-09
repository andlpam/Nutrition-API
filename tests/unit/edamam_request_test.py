
import unittest
import pytest
from pydantic import ValidationError
from typing import Dict, Any

from schemas.edamam_schemas.edamam_request_schemas import (
    MealPlanRequest, Plan, Section, Predicate, Range,
    HealthPredicate, DietPredicate, CautionPredicate, CuisinePredicate,
    MealPredicate, DishPredicate, OnlyDishPredicate, SourcePredicate,
    SourceNamePredicate, AllPredicate, AnyPredicate, NotPredicate,
    WhenPredicate, WhenClause
)
from src.schemas.enums import (
    DietLabel, HealthLabel, MealType, DishType, CuisineType, 
    NutrientTag, CautionLabel
)


class TestMealPlanRequest:
    @pytest.fixture
    def sample_request_data(self) -> Dict[str, Any]:
        return {
            "size": 3,
            "plan": {
                "accept": {
                    "all": [
                        {"diet": ["balanced"]},
                        {"health": ["VEGETARIAN"]}
                    ]
                },
                "fit": {
                    "ENERC_KCAL": {"min": 1800, "max": 2200},
                    "PROCNT": {"min": 50}
                },
                "sections": {
                    "Breakfast": {
                        "accept": {"meal": ["Breakfast"]},
                        "fit": {"FAT": {"max": 20}}
                    },
                    "Lunch": {
                        "accept": {"meal": ["Lunch"]},
                        "sections": {
                            "Main Course": {"accept": {"dish": ["Main course"]}},
                            "Side Salad": {"accept": {"dish": ["Salad"]}}
                        }
                    },
                    "Dinner": {
                        "accept": {
                            "any": [
                                {"cuisine": ["Italian"]},
                                {"cuisine": ["Mexican"]}
                            ]
                        },
                        "fit": {"PROCNT": {"min": 30}}
                    }
                }
            }
        }

    def test_valid_meal_plan_request(self, sample_request_data):
        """Test valid meal plan request with case insensitive enum handling"""
        meal_plan = MealPlanRequest.model_validate(sample_request_data)
        
        assert meal_plan.size == 3
        assert meal_plan.plan.fit[NutrientTag.PROCNT].min == 50
        
        # Test nested predicate access
        overall_health_predicate = meal_plan.plan.accept.root.all[1].root
        assert overall_health_predicate.health[0] == HealthLabel.VEGETARIAN
        
        # Test nested section access
        lunch_main_dish = meal_plan.plan.sections["Lunch"].sections["Main Course"].accept.root.dish[0]
        assert lunch_main_dish == DishType.MAIN_COURSE
        
        breakfast_meal_type = meal_plan.plan.sections["Breakfast"].accept.root.meal[0]
        assert breakfast_meal_type == MealType.BREAKFAST

    def test_minimal_request(self):
        """Test minimal valid request"""
        data = {
            "size": 1,
            "plan": {}
        }
        meal_plan = MealPlanRequest.model_validate(data)
        assert meal_plan.size == 1
        assert meal_plan.plan.accept is None
        assert meal_plan.plan.fit is None

    def test_invalid_size_zero(self):
        """Test that size of 0 raises validation error"""
        data = {
            "size": 0,
            "plan": {}
        }
        with pytest.raises(ValidationError, match="Input should be greater than 0"):
            MealPlanRequest.model_validate(data)

    def test_invalid_size_negative(self):
        """Test that negative size raises validation error"""
        data = {
            "size": -5,
            "plan": {}
        }
        with pytest.raises(ValidationError, match="Input should be greater than 0"):
            MealPlanRequest.model_validate(data)

    def test_missing_required_fields(self):
        """Test missing required fields"""
        with pytest.raises(ValidationError):
            MealPlanRequest.model_validate({"size": 3})
        
        with pytest.raises(ValidationError):
            MealPlanRequest.model_validate({"plan": {}})

    def test_extra_fields_forbidden(self):
        """Test that extra fields are forbidden"""
        data = {
            "size": 3,
            "plan": {},
            "extra_field": "should not be allowed"
        }
        with pytest.raises(ValidationError, match="Extra inputs are not permitted"):
            MealPlanRequest.model_validate(data)


class TestPredicates:
    def test_health_predicate_valid(self):
        """Test valid health predicate"""
        data = {"health": ["vegetarian", "gluten-free"]}
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, HealthPredicate)
        assert HealthLabel.VEGETARIAN in predicate.root.health
        assert HealthLabel.GLUTEN_FREE in predicate.root.health

    def test_diet_predicate_valid(self):
        """Test valid diet predicate"""
        data = {"diet": ["balanced", "high-protein"]}
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, DietPredicate)
        assert DietLabel.BALANCED in predicate.root.diet

    def test_cuisine_predicate_valid(self):
        """Test valid cuisine predicate"""
        data = {"cuisine": ["Italian", "Mexican"]}
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, CuisinePredicate)
        assert CuisineType.ITALIAN in predicate.root.cuisine

    def test_meal_predicate_valid(self):
        """Test valid meal predicate"""
        data = {"meal": ["breakfast", "lunch"]}
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, MealPredicate)
        assert MealType.BREAKFAST in predicate.root.meal

    def test_dish_predicate_valid(self):
        """Test valid dish predicate"""
        data = {"dish": ["main course", "salad"]}
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, DishPredicate)
        assert DishType.MAIN_COURSE in predicate.root.dish

    def test_only_dish_predicate_valid(self):
        """Test valid only-dish predicate with alias"""
        data = {"only-dish": ["dessert"]}
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, OnlyDishPredicate)
        assert DishType.DESSERT in predicate.root.only_dish

    def test_source_predicate_valid(self):
        """Test valid source predicate"""
        data = {"source": ["Food Network", "Bon Appétit"]}
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, SourcePredicate)
        assert "Food Network" in predicate.root.source

    def test_source_name_predicate_valid(self):
        """Test valid source-name predicate with alias"""
        data = {"source-name": ["Chef John", "Martha Stewart"]}
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, SourceNamePredicate)
        assert "Chef John" in predicate.root.source_name

    def test_caution_predicate_valid(self):
        """Test valid caution predicate"""
        data = {"caution": ["tree-nuts", "shellfish"]}
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, CautionPredicate)
        assert CautionLabel.TREE_NUTS in predicate.root.caution

    def test_all_predicate_valid(self):
        """Test valid all predicate"""
        data = {
            "all": [
                {"diet": ["balanced"]},
                {"health": ["vegetarian"]}
            ]
        }
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, AllPredicate)
        assert len(predicate.root.all) == 2

    def test_any_predicate_valid(self):
        """Test valid any predicate"""
        data = {
            "any": [
                {"cuisine": ["Italian"]},
                {"cuisine": ["Mexican"]}
            ]
        }
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, AnyPredicate)
        assert len(predicate.root.any) == 2

    def test_not_predicate_valid(self):
        """Test valid not predicate"""
        data = {
            "not": {"health": ["dairy-free"]}
        }
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, NotPredicate)
        assert isinstance(predicate.root.not_.root, HealthPredicate)

    def test_when_predicate_valid(self):
        """Test valid when predicate"""
        data = {
            "when": {
                "condition": {"meal": ["breakfast"]},
                "require": {"health": ["low-sugar"]}
            }
        }
        predicate = Predicate.model_validate(data)
        assert isinstance(predicate.root, WhenPredicate)
        assert isinstance(predicate.root.when.condition.root, MealPredicate)
        assert isinstance(predicate.root.when.require.root, HealthPredicate)

    def test_predicate_multiple_keys_error(self):
        """Test that predicate with multiple keys raises error"""
        data = {"health": ["vegetarian"], "diet": ["balanced"]}
        with pytest.raises(ValidationError, match="Predicate input must be a dictionary"):
            Predicate.model_validate(data)

    def test_predicate_empty_dict_error(self):
        """Test that empty predicate dict raises error"""
        data = {}
        with pytest.raises(ValidationError, match="Predicate input must be a dictionary"):
            Predicate.model_validate(data)

    def test_predicate_unknown_key_error(self):
        """Test that unknown predicate key raises error"""
        data = {"unknown_predicate": ["value"]}
        with pytest.raises(ValidationError, match="Unknown predicate key"):
            Predicate.model_validate(data)

    def test_invalid_enum_values(self):
        """Test invalid enum values in predicates"""
        invalid_cases = [
            {"health": ["not-a-health-label"]},
            {"diet": ["not-a-diet-label"]},
            {"meal": ["not-a-meal-type"]},
            {"dish": ["not-a-dish-type"]},
            {"cuisine": ["not-a-cuisine-type"]}
        ]
        
        for case in invalid_cases:
            with pytest.raises(ValidationError):
                Predicate.model_validate(case)


class TestRange:
    def test_range_both_min_max(self):
        """Test range with both min and max values"""
        range_obj = Range(min=100.0, max=200.0)
        assert range_obj.min == 100.0
        assert range_obj.max == 200.0

    def test_range_only_min(self):
        """Test range with only min value"""
        range_obj = Range(min=50.0)
        assert range_obj.min == 50.0
        assert range_obj.max is None

    def test_range_only_max(self):
        """Test range with only max value"""
        range_obj = Range(max=300.0)
        assert range_obj.min is None
        assert range_obj.max == 300.0

    def test_range_empty(self):
        """Test empty range"""
        range_obj = Range()
        assert range_obj.min is None
        assert range_obj.max is None


class TestSection:
    def test_section_with_accept_and_fit(self):
        """Test section with accept predicate and fit constraints"""
        data = {
            "accept": {"meal": ["breakfast"]},
            "fit": {"ENERC_KCAL": {"min": 300, "max": 500}}
        }
        section = Section.model_validate(data)
        assert isinstance(section.accept.root, MealPredicate)
        assert section.fit[NutrientTag.ENERC_KCAL].min == 300

    def test_section_with_nested_sections(self):
        """Test section with nested sections"""
        data = {
            "sections": {
                "Main": {"accept": {"dish": ["main course"]}},
                "Side": {"accept": {"dish": ["side dish"]}}
            }
        }
        section = Section.model_validate(data)
        assert "Main" in section.sections
        assert "Side" in section.sections
        assert isinstance(section.sections["Main"].accept.root, DishPredicate)

    def test_section_with_exclude_urls(self):
        """Test section with exclude URLs"""
        data = {
            "exclude": [
                "https://example.com/recipe1",
                "https://example.com/recipe2"
            ]
        }
        section = Section.model_validate(data)
        assert len(section.exclude) == 2
        assert str(section.exclude[0]) == "https://example.com/recipe1"

    def test_section_empty(self):
        """Test empty section"""
        section = Section.model_validate({})
        assert section.accept is None
        assert section.fit is None
        assert section.exclude is None
        assert section.sections is None

    def test_section_invalid_exclude_url(self):
        """Test section with invalid exclude URL"""
        data = {
            "exclude": ["not-a-valid-url"]
        }
        with pytest.raises(ValidationError):
            Section.model_validate(data)


class TestPlan:
    def test_plan_comprehensive(self):
        """Test comprehensive plan with all features"""
        data = {
            "accept": {"all": [{"diet": ["balanced"]}, {"health": ["vegetarian"]}]},
            "fit": {
                "ENERC_KCAL": {"min": 1800, "max": 2200},
                "PROCNT": {"min": 50},
                "FAT": {"max": 100}
            },
            "exclude": ["https://example.com/excluded-recipe"],
            "sections": {
                "Breakfast": {
                    "accept": {"meal": ["breakfast"]},
                    "fit": {"ENERC_KCAL": {"min": 300, "max": 500}}
                },
                "Lunch": {
                    "sections": {
                        "Main": {"accept": {"dish": ["main course"]}},
                        "Side": {"accept": {"dish": ["side dish"]}}
                    }
                }
            }
        }
        plan = Plan.model_validate(data)
        
        assert isinstance(plan.accept.root, AllPredicate)
        assert len(plan.fit) == 3
        assert len(plan.exclude) == 1
        assert len(plan.sections) == 2
        assert "Breakfast" in plan.sections
        assert "Lunch" in plan.sections

    def test_plan_empty(self):
        """Test empty plan"""
        plan = Plan.model_validate({})
        assert plan.accept is None
        assert plan.fit is None
        assert plan.exclude is None
        assert plan.sections is None


class TestComplexScenarios:
    def test_deeply_nested_meal_plan(self):
        """Test deeply nested meal plan structure"""
        data = {
            "size": 7,
            "plan": {
                "accept": {
                    "all": [
                        {"diet": ["balanced"]},
                        {
                            "not": {
                                "any": [
                                    {"caution": ["tree-nuts"]},
                                    {"caution": ["shellfish"]}
                                ]
                            }
                        }
                    ]
                },
                "sections": {
                    "Monday": {
                        "sections": {
                            "Breakfast": {
                                "accept": {"meal": ["breakfast"]},
                                "fit": {"ENERC_KCAL": {"min": 300, "max": 500}},
                                "sections": {
                                    "Main": {"accept": {"dish": ["main course"]}},
                                    "Drink": {"accept": {"dish": ["drinks"]}}
                                }
                            }
                        }
                    }
                }
            }
        }
        meal_plan = MealPlanRequest.model_validate(data)
        
        # Navigate to deeply nested structure
        monday_breakfast = meal_plan.plan.sections["Monday"].sections["Breakfast"]
        assert monday_breakfast.fit[NutrientTag.ENERC_KCAL].min == 300
        assert "Main" in monday_breakfast.sections
        assert "Drink" in monday_breakfast.sections

    def test_all_nutrient_tags(self):
        """Test meal plan with various nutrient constraints"""
        data = {
            "size": 3,
            "plan": {
                "fit": {
                    "ENERC_KCAL": {"min": 1800, "max": 2200},
                    "PROCNT": {"min": 50},
                    "FAT": {"max": 70},
                    "FIBTG": {"min": 25},
                    "NA": {"max": 2300},
                    "SUGAR": {"max": 50},
                    "CA": {"min": 1000},
                    "FE": {"min": 18}
                }
            }
        }
        meal_plan = MealPlanRequest.model_validate(data)
        
        assert len(meal_plan.plan.fit) == 8
        assert meal_plan.plan.fit[NutrientTag.ENERC_KCAL].min == 1800
        assert meal_plan.plan.fit[NutrientTag.PROCNT].min == 50
        assert meal_plan.plan.fit[NutrientTag.FIBTG].min == 25

    def test_complex_predicate_combinations(self):
        """Test complex predicate combinations"""
        data = {
            "size": 5,
            "plan": {
                "accept": {
                    "all": [
                        {
                            "any": [
                                {"cuisine": ["Italian"]},
                                {"cuisine": ["Mediterranean"]}
                            ]
                        },
                        {
                            "not": {
                                "caution": ["dairy"]
                            }
                        },
                        {
                            "when": {
                                "condition": {"meal": ["dinner"]},
                                "require": {"health": ["high-protein"]}
                            }
                        }
                    ]
                }
            }
        }
        meal_plan = MealPlanRequest.model_validate(data)
        
        all_predicate = meal_plan.plan.accept.root
        assert isinstance(all_predicate, AllPredicate)
        assert len(all_predicate.all) == 3
        
        # Check nested any predicate
        any_predicate = all_predicate.all[0].root
        assert isinstance(any_predicate, AnyPredicate)
        
        # Check nested not predicate
        not_predicate = all_predicate.all[1].root
        assert isinstance(not_predicate, NotPredicate)
        
        # Check nested when predicate
        when_predicate = all_predicate.all[2].root
        assert isinstance(when_predicate, WhenPredicate)

    def test_edge_case_empty_lists(self):
        """Test edge cases with empty lists"""
        data = {
            "size": 1,
            "plan": {
                "accept": {"health": []},  # Empty list should be valid
                "exclude": []  # Empty exclude list
            }
        }
        meal_plan = MealPlanRequest.model_validate(data)
        assert len(meal_plan.plan.accept.root.health) == 0
        assert len(meal_plan.plan.exclude) == 0

    def test_case_insensitive_enum_handling(self):
        """Test comprehensive case insensitive enum handling"""
        test_cases = [
            {"health": ["VEGETARIAN", "gluten-free", "Dairy-Free"]},
            {"diet": ["BALANCED", "high-protein", "Low-Carb"]},
            {"meal": ["BREAKFAST", "lunch", "Dinner"]},
            {"dish": ["MAIN COURSE", "side dish", "Dessert"]},
            {"cuisine": ["ITALIAN", "mexican", "Asian"]}
        ]
        
        for case in test_cases:
            predicate = Predicate.model_validate(case)
            # Should not raise any validation errors
            assert predicate.root is not None


if __name__ == '__main__':
    pytest.main([__file__])
