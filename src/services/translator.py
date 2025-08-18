"""
The objective of the translator is to ensure that we can pass the code from app schemas to external apis safely
"""
from ..domain.nutrients_constraints import FilterStartingPlans
from ..db.models import User
class InformationTranslator:
    def __init__(self, filter_starting_plans: FilterStartingPlans, user_information : User):
        self.filter_starting_plans = filter_starting_plans
        self.user_information = user_information
        
    def __
