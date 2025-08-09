
import pytest
from pydantic import ValidationError
from typing import Dict, Any

from schemas.edamam_schemas.edamam_response_schemas import (
    Link, Links, NutrientInfo, Ingredient, Digest, Images, Recipe,
    RecipeAssigned, Selection, MealSection, ValidateMeals, MealPlanResponse
)
from src.schemas.enums import MealType, ResponseStatusEdamam


class TestLink:
    def test_link_valid_data(self):
        data = {
            "title": "Recipe Link",
            "href": "https://www.example.com/recipe"
        }
        link = Link(**data)
        assert link.title == "Recipe Link"
        assert str(link.href) == "https://www.example.com/recipe"

    def test_link_empty_title(self):
        data = {
            "href": "https://www.example.com/recipe"
        }
        link = Link(**data)
        assert link.title == ""

    def test_link_invalid_url(self):
        data = {
            "title": "Recipe Link",
            "href": "not-a-url"
        }
        with pytest.raises(ValidationError):
            Link(**data)


class TestLinks:
    def test_links_valid_data(self):
        data = {
            "self": {
                "title": "Self Link",
                "href": "https://www.example.com/self"
            }
        }
        links = Links(**data)
        assert links.self_link.title == "Self Link"
        assert str(links.self_link.href) == "https://www.example.com/self"


class TestNutrientInfo:
    def test_nutrient_info_valid(self):
        data = {
            "label": "Protein",
            "quantity": 25.5,
            "unit": "g"
        }
        nutrient = NutrientInfo(**data)
        assert nutrient.label == "Protein"
        assert nutrient.quantity == 25.5
        assert nutrient.unit == "g"

    def test_nutrient_info_missing_fields(self):
        data = {
            "label": "Protein",
            "unit": "g"
        }
        with pytest.raises(ValidationError):
            NutrientInfo(**data)


class TestIngredient:
    def test_ingredient_minimal_data(self):
        data = {
            "text": "1 cup flour"
        }
        ingredient = Ingredient(**data)
        assert ingredient.text == "1 cup flour"
        assert ingredient.quantity is None
        assert ingredient.measure is None

    def test_ingredient_full_data(self):
        data = {
            "text": "1 cup flour",
            "quantity": 1.0,
            "measure": "cup",
            "food": "flour",
            "weight": 125.0,
            "foodCategory": "grains",
            "foodId": "flour_001",
            "image": "https://example.com/flour.jpg"
        }
        ingredient = Ingredient(**data)
        assert ingredient.text == "1 cup flour"
        assert ingredient.quantity == 1.0
        assert ingredient.food_category == "grains"
        assert ingredient.food_id == "flour_001"

    def test_ingredient_invalid_image_url(self):
        data = {
            "text": "1 cup flour",
            "image": "not-a-url"
        }
        with pytest.raises(ValidationError):
            Ingredient(**data)


class TestDigest:
    def test_digest_without_sub(self):
        data = {
            "label": "Fat",
            "tag": "FAT",
            "schemaOrgTag": "fatContent",
            "total": 15.5,
            "hasRDI": True,
            "daily": 23.8,
            "unit": "g"
        }
        digest = Digest(**data)
        assert digest.label == "Fat"
        assert digest.schema_value == "fatContent"
        assert digest.has_rdl is True
        assert digest.sub is None

    def test_digest_with_sub(self):
        sub_digest_data = {
            "label": "Saturated Fat",
            "tag": "FASAT",
            "schemaOrgTag": "saturatedFatContent",
            "total": 5.2,
            "hasRDI": True,
            "daily": 26.0,
            "unit": "g"
        }
        data = {
            "label": "Fat",
            "tag": "FAT",
            "schemaOrgTag": "fatContent",
            "total": 15.5,
            "hasRDI": True,
            "daily": 23.8,
            "unit": "g",
            "sub": [sub_digest_data]
        }
        digest = Digest(**data)
        assert len(digest.sub) == 1
        assert digest.sub[0].label == "Saturated Fat"


class TestImages:
    def test_images_all_sizes(self):
        data = {
            "THUMBNAIL": "https://example.com/thumb.jpg",
            "SMALL": "https://example.com/small.jpg",
            "REGULAR": "https://example.com/regular.jpg",
            "LARGE": "https://example.com/large.jpg"
        }
        images = Images(**data)
        assert str(images.thumbnail) == "https://example.com/thumb.jpg"
        assert str(images.large) == "https://example.com/large.jpg"

    def test_images_partial(self):
        data = {
            "SMALL": "https://example.com/small.jpg",
            "REGULAR": "https://example.com/regular.jpg"
        }
        images = Images(**data)
        assert images.thumbnail is None
        assert str(images.small) == "https://example.com/small.jpg"


class TestRecipe:
    @pytest.fixture
    def sample_recipe_data(self) -> Dict[str, Any]:
        return {
            "uri": "http://www.edamam.com/ontologies/edamam.owl#recipe_123",
            "label": "Chicken Parmesan",
            "image": "https://example.com/chicken.jpg",
            "source": "Food Network",
            "url": "https://foodnetwork.com/chicken-parmesan",
            "shareAs": "https://share.com/chicken-parmesan",
            "yield": 4,
            "dietLabels": ["High-Protein"],
            "healthLabels": ["Dairy-Free"],
            "cautions": ["Contains gluten"],
            "ingredientLines": ["2 chicken breasts", "1 cup breadcrumbs"],
            "ingredients": [
                {
                    "text": "2 chicken breasts",
                    "quantity": 2.0,
                    "measure": "piece",
                    "food": "chicken breast"
                }
            ],
            "calories": 450.5,
            "totalWeight": 300.0,
            "totalTime": 45.0,
            "cuisineType": ["Italian"],
            "mealType": ["Lunch", "Dinner"],
            "dishType": ["Main course"],
            "totalNutrients": {
                "ENERC_KCAL": {
                    "label": "Energy",
                    "quantity": 450.5,
                    "unit": "kcal"
                }
            },
            "totalDaily": {
                "ENERC_KCAL": {
                    "label": "Energy",
                    "quantity": 22.5,
                    "unit": "%"
                }
            },
            "digest": [
                {
                    "label": "Fat",
                    "tag": "FAT",
                    "schemaOrgTag": "fatContent",
                    "total": 15.5,
                    "hasRDI": True,
                    "daily": 23.8,
                    "unit": "g"
                }
            ]
        }

    def test_recipe_valid_data(self, sample_recipe_data):
        recipe = Recipe(**sample_recipe_data)
        assert recipe.label == "Chicken Parmesan"
        assert recipe.yield_value == 4
        assert recipe.calories == 450.5
        assert MealType.LUNCH in recipe.meal_type
        assert len(recipe.ingredients) == 1

    def test_recipe_missing_required_fields(self):
        data = {
            "label": "Chicken Parmesan"
        }
        with pytest.raises(ValidationError):
            Recipe(**data)

    def test_recipe_invalid_meal_type(self, sample_recipe_data):
        sample_recipe_data["mealType"] = ["InvalidMealType"]
        with pytest.raises(ValidationError):
            Recipe(**sample_recipe_data)


class TestRecipeAssigned:
    def test_recipe_assigned_valid(self):
        data = {
            "assigned": "https://api.edamam.com/recipe/123",
            "_links": {
                "self": {
                    "title": "Recipe Link",
                    "href": "https://api.edamam.com/recipe/123"
                }
            }
        }
        recipe_assigned = RecipeAssigned(**data)
        assert str(recipe_assigned.assigned) == "https://api.edamam.com/recipe/123"
        assert recipe_assigned.links.self_link.title == "Recipe Link"


class TestMealSection:
    def test_meal_section_with_assigned(self):
        data = {
            "status": "ok",
            "assigned": [
                {
                    "assigned": "https://api.edamam.com/recipe/123",
                    "_links": {
                        "self": {
                            "title": "Recipe Link",
                            "href": "https://api.edamam.com/recipe/123"
                        }
                    }
                }
            ]
        }
        meal_section = MealSection(**data)
        assert meal_section.status == ResponseStatusEdamam.OK
        assert len(meal_section.assigned) == 1
        assert meal_section.sections is None

    def test_meal_section_with_nested_sections(self):
        data = {
            "status": "ok",
            "sections": [
                {
                    "status": "ok",
                    "assigned": []
                }
            ]
        }
        meal_section = MealSection(**data)
        assert meal_section.status == ResponseStatusEdamam.OK
        assert len(meal_section.sections) == 1
        assert meal_section.assigned is None

    def test_meal_section_invalid_status(self):
        data = {
            "status": "invalid_status"
        }
        with pytest.raises(ValidationError):
            MealSection(**data)


class TestSelection:
    def test_selection_valid(self):
        data = {
            "sections": [
                {
                    "status": "ok",
                    "assigned": []
                }
            ]
        }
        selection = Selection(**data)
        assert len(selection.sections) == 1
        assert selection.sections[0].status == ResponseStatusEdamam.OK


class TestValidateMeals:
    def test_validate_meals_with_warnings(self):
        data = {
            "status": "ok",
            "warnings": ["Some nutritional data missing"],
            "selection": [
                {
                    "sections": [
                        {
                            "status": "ok",
                            "assigned": []
                        }
                    ]
                }
            ]
        }
        validate_meals = ValidateMeals(**data)
        assert validate_meals.status == ResponseStatusEdamam.OK
        assert len(validate_meals.warnings) == 1
        assert validate_meals.warnings[0] == "Some nutritional data missing"

    def test_validate_meals_without_warnings(self):
        data = {
            "status": "ok",
            "selection": [
                {
                    "sections": [
                        {
                            "status": "ok",
                            "assigned": []
                        }
                    ]
                }
            ]
        }
        validate_meals = ValidateMeals(**data)
        assert validate_meals.warnings is None


class TestMealPlanResponse:
    def test_meal_plan_response_valid(self):
        data = {
            "status": "ok",
            "selection": [
                {
                    "sections": [
                        {
                            "status": "ok",
                            "assigned": [
                                {
                                    "assigned": "https://api.edamam.com/recipe/123",
                                    "_links": {
                                        "self": {
                                            "title": "Recipe Link",
                                            "href": "https://api.edamam.com/recipe/123"
                                        }
                                    }
                                }
                            ]
                        }
                    ]
                }
            ]
        }
        response = MealPlanResponse(**data)
        assert response.status == ResponseStatusEdamam.OK
        assert len(response.selection) == 1
        assert len(response.selection[0].sections) == 1

    def test_meal_plan_response_missing_status(self):
        data = {
            "selection": []
        }
        with pytest.raises(ValidationError):
            MealPlanResponse(**data)


class TestComplexScenarios:
    def test_nested_meal_plan_structure(self):
        """Test a realistic nested meal plan structure"""
        data = {
            "status": "ok",
            "selection": [
                {
                    "sections": [
                        {
                            "status": "ok",
                            "sections": [
                                {
                                    "status": "ok",
                                    "assigned": [
                                        {
                                            "assigned": "https://api.edamam.com/recipe/breakfast",
                                            "_links": {
                                                "self": {
                                                    "title": "Breakfast Recipe",
                                                    "href": "https://api.edamam.com/recipe/breakfast"
                                                }
                                            }
                                        }
                                    ]
                                }
                            ]
                        }
                    ]
                }
            ]
        }
        response = MealPlanResponse(**data)
        assert response.status == ResponseStatusEdamam.OK
        # Navigate to deeply nested assigned recipe
        breakfast_recipe = response.selection[0].sections[0].sections[0].assigned[0]
        assert str(breakfast_recipe.assigned) == "https://api.edamam.com/recipe/breakfast"

    def test_validation_with_extra_fields(self):
        """Test that extra fields are ignored due to extra='ignore' config"""
        data = {
            "status": "ok",
            "selection": [],
            "extraField": "should be ignored",
            "anotherExtra": 123
        }
        response = MealPlanResponse(**data)
        assert response.status == ResponseStatusEdamam.OK
        assert len(response.selection) == 0
        # Extra fields should be ignored, not cause errors
