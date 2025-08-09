from ..db.models import User, NutriPlan
from typing import List
from .tdee_calculator import TDEECalculator
from ..schemas.enums import CuisineType, UserEthnicity, UserObjective, TrainingTypes

"""
Conjunto de regras heuristicas para a primeira criacao de planos nutricionais """
class HeuristicCreativePlan:
    def __init__(self, user_information : User):
        self.user_information = user_information
        
        
    def daily_macro_distribution(self) -> dict:
        """
        Calculate the macro distribution based on user information and TDEE.
        """
        """The rule is to make sure the person gets first all the necessary proteins"""
        params = {}
        tdee_calculator = TDEECalculator(self.user_information)
        tdee = tdee_calculator.calculate_tdee()
        match self.user_information.training_type:
            case TrainingTypes.STRENGTH:
                params['protein'] = 0.25 * tdee / 4
                params['carbs'] = 0.5 * tdee / 4
                params['fat'] = 0.25 * tdee / 9
            case TrainingTypes.EXPLOSIVE:
                params['protein'] = 0.20 * tdee / 4
                params['carbs'] = 0.6 * tdee / 4
                params['fat'] = 0.20 * tdee / 9

            case TrainingTypes.ENDURANCE:
                params['protein'] = 0.15 * tdee / 4
                params['carbs'] = 0.65 * tdee / 4
                params['fat'] = 0.20 * tdee / 9
            case _:
                params['protein'] = 0.25 * tdee / 4
                params['carbs'] = 0.45 * tdee / 4
                params['fat'] = 0.30 * tdee / 9
        return params
    
    

                
    