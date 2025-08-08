from ..db.models import UserInformation, NutriPlan
from typing import List

class HeuristicCreativePlan:
    def __init__(self, user_information : UserInformation, nutri_plans_available : List[NutriPlan]):
        self.user_information = user_information
        self.nutri_plans_available = nutri_plans_available