from ...src.services.edamam_service import EdamamService
from ...src.domain.dietary_constraints import DietaryConstraints
from ...src.domain.nutrients_constraints import NutrientsConstraints
from ...src.schemas.user_schemas import UserParametersInput
from ...src.schemas.enums import UserSex, UserEthnicity, TrainingTypes, UserObjective, UserActivityEdamam, Allergens, CautionLabel, DietaryApproach
from ...src.services.translator import InformationTranslator
import pytest

"""
Test the meal planner request with constraints
"""

"""
Primeiro passo- criar varios individuos e testar los
"""

class TestMealPlannerCreation:

    @pytest.fixture(scope="module")
    def user_parameters() -> UserParametersInput:
        return UserParametersInput(
            sex=UserSex.MALE,
            age=23,
            ethnicity=UserEthnicity.WHITE_EUROPEAN,
            height=175,
            weight=70,
            training_type=TrainingTypes.EXPLOSIVE,
            objective=UserObjective.WEIGHT_LOSS,
            living_country="Portugal",
            
            allergies=[Allergens.PEANUT, Allergens.SOY],
            intolerances=[CautionLabel.GLUTEN, CautionLabel.LACTOSE],
            dietary_approach=DietaryApproach.MEDITERRANEAN,
            activity=UserActivityEdamam.MODERATELY_ACTIVE,
            body_fat_percentage=15.3)


    @pytest.fixture(scope="module")
    def dietary_constraints(user_parameters):
        return DietaryConstraints(user_parameters)
    
    @pytest.fixture(scope="module")
    def nutrients_constraints(user_parameters):
        return NutrientsConstraints(user_parameters)
    
    @pytest.fixture(scope="module")
    def built_request(dietary_constraints, nutrients_constraints):
        translator = InformationTranslator()
        return translator.construct_request_meal_plan(dietary_constraints, nutrients_constraints)

    # Need to test the built_request too
    @pytest.fixture(scope="module")
    def edamam_service():
        return EdamamService()
    
    async def test_meal_planner_request(built_request, edamam_service):
        