from ..db.models import User, NutriPlan
from typing import List, Dict, Tuple
from .tdee_calculator import TDEECalculator
from ..schemas.enums import CuisineType, UserEthnicity, UserObjective, TrainingTypes, NutrientTag, HealthLabel, DietLabel
from datetime import datetime, timedelta

"""
Conjunto de regras heuristicas dos primeiros planos nutricionais 
"""
class FilterStartingPlans:
    def __init__(self, user_information: User):
        self.user_information = user_information
        self.tdee = TDEECalculator(self.user_information).calculate_tdee()
        
    def daily_macro_distribution(self) -> Dict[str, float]:
        """
        Calculate the macro distribution based on user information and TDEE.
        The rule is to make sure the person gets first all the necessary proteins
        """
        params = {}
        
        match self.user_information.training_type:
            case TrainingTypes.STRENGTH:
                params['protein'] = 0.25 * self.tdee / 4
                params['carbs'] = 0.5 * self.tdee / 4
                params['fat'] = 0.25 * self.tdee / 9
            case TrainingTypes.EXPLOSIVE:
                params['protein'] = 0.20 * self.tdee / 4
                params['carbs'] = 0.6 * self.tdee / 4
                params['fat'] = 0.20 * self.tdee / 9
            case TrainingTypes.ENDURANCE:
                params['protein'] = 0.15 * self.tdee / 4
                params['carbs'] = 0.65 * self.tdee / 4
                params['fat'] = 0.20 * self.tdee / 9
            case _:
                params['protein'] = 0.25 * self.tdee / 4
                params['carbs'] = 0.45 * self.tdee / 4
                params['fat'] = 0.30 * self.tdee / 9
        return params
    
    def meals_per_day_frequency(self) -> int:
        """
        Determine optimal meal frequency based on training type and objectives
        """
        base_meals = 3  # breakfast, lunch, dinner
        
        match self.user_information.training_type:
            case TrainingTypes.STRENGTH:
                # Strength athletes benefit from frequent protein intake
                return 5  # 3 main meals + 2 snacks
            case TrainingTypes.EXPLOSIVE:
                # Need consistent energy for power output
                return 4  # 3 main meals + 1 pre/post workout snack
            case TrainingTypes.ENDURANCE:
                # Higher caloric needs, frequent refueling
                return 6  # 3 main meals + 3 snacks
            case _:
                return base_meals
    
    def priority_micronutrients_by_sport(self) -> Dict[str, List[str]]:
        """
        Define priority micronutrients based on training type
        """
        base_nutrients = ["VITC", "VITD", "CA", "FE", "ZN", "MG"]
        
        sport_specific = {
            TrainingTypes.STRENGTH: [
                "PROCNT",  # Protein for muscle synthesis
                "ZN",      # Zinc for testosterone production
                "MG",      # Magnesium for muscle function
                "VITD",    # Vitamin D for bone health
                "CA",      # Calcium for bone health
                "FE"       # Iron for oxygen transport
            ],
            TrainingTypes.EXPLOSIVE: [
                "CHOCDF.net",  # Net carbs for quick energy
                "NA",          # Sodium for nerve function
                "K",           # Potassium for muscle contractions
                "VITB6A",      # B6 for energy metabolism
                "MG",          # Magnesium for explosive movements
                "PROCNT"       # Protein for power
            ],
            TrainingTypes.ENDURANCE: [
                "CHOCDF.net",  # Sustained energy
                "FE",          # Iron for oxygen transport
                "VITB12",      # B12 for red blood cell formation
                "FOLFD",       # Folate for red blood cells
                "K",           # Potassium for endurance
                "NA",          # Sodium replacement from sweat
                "MG"           # Magnesium for endurance
            ]
        }
        
        return sport_specific.get(self.user_information.training_type, base_nutrients)
    
    def hydration_requirements(self) -> Dict[str, float]:
        """
        Calculate hydration needs based on training type and body weight
        Returns water in liters and electrolyte recommendations
        """
        base_water = self.user_information.weight * 0.035  # 35ml per kg baseline
        
        training_multipliers = {
            TrainingTypes.STRENGTH: 1.2,      # Moderate increase
            TrainingTypes.EXPLOSIVE: 1.3,     # Higher intensity, more sweating
            TrainingTypes.ENDURANCE: 1.8,     # Highest fluid needs
        }
        
        multiplier = training_multipliers.get(self.user_information.training_type, 1.1)
        total_water = base_water * multiplier
        
        # Electrolyte needs (mg per day)
        electrolytes = {
            "sodium_mg": 2300 if self.user_information.training_type == TrainingTypes.ENDURANCE else 1500,
            "potassium_mg": 3500 if self.user_information.training_type in [TrainingTypes.ENDURANCE, TrainingTypes.EXPLOSIVE] else 2600,
            "magnesium_mg": 400 if self.user_information.training_type == TrainingTypes.STRENGTH else 320,
            "calcium_mg": 1200 if self.user_information.training_type == TrainingTypes.STRENGTH else 1000
        }
        
        return {
            "daily_water_liters": round(total_water, 2),
            "pre_workout_ml": 500,
            "during_workout_ml_per_hour": 150 + (50 * (multiplier - 1)),
            "post_workout_ml": 600,
            **electrolytes
        }
    
    def meal_timing_strategy(self) -> Dict[str, Dict[str, str]]:
        """
        Define meal timing based on training type for optimal performance
        """
        base_timing = {
            "breakfast": {"time": "07:00-08:00", "focus": "balanced_start"},
            "lunch": {"time": "12:00-13:00", "focus": "sustained_energy"},
            "dinner": {"time": "19:00-20:00", "focus": "recovery"}
        }
        
        training_specific = {
            TrainingTypes.STRENGTH: {
                **base_timing,
                "pre_workout": {"time": "1-2h before training", "focus": "moderate_carbs_protein"},
                "post_workout": {"time": "within 30min", "focus": "high_protein_simple_carbs"}
            },
            TrainingTypes.EXPLOSIVE: {
                **base_timing,
                "pre_workout": {"time": "2-3h before training", "focus": "high_carbs_moderate_protein"},
                "post_workout": {"time": "within 45min", "focus": "carbs_protein_2to1_ratio"}
            },
            TrainingTypes.ENDURANCE: {
                **base_timing,
                "pre_workout": {"time": "3-4h before training", "focus": "high_carbs_low_fat"},
                "during_workout": {"time": "every 45-60min", "focus": "simple_carbs_electrolytes"},
                "post_workout": {"time": "within 60min", "focus": "carbs_protein_3to1_ratio"}
            }
        }
        
        return training_specific.get(self.user_information.training_type, base_timing)
    
    def weekly_nutrition_constraints(self) -> Dict[str, any]:
        """
        Define 7-day nutrition plan constraints
        """
        daily_macros = self.daily_macro_distribution()
        hydration = self.hydration_requirements()
        meals_per_day = self.meals_per_day_frequency()
        
        return {
            "plan_duration_days": 7,
            "daily_calorie_target": self.tdee,
            "daily_calorie_variance": 150,  # Allow 150 cal variance per day
            "weekly_macro_targets": {
                "protein_grams_per_day": daily_macros['protein'],
                "carbs_grams_per_day": daily_macros['carbs'],
                "fat_grams_per_day": daily_macros['fat']
            },
            "meals_per_day": meals_per_day,
            "hydration_requirements": hydration,
            "priority_nutrients": self.priority_micronutrients_by_sport(),
            "meal_timing": self.meal_timing_strategy(),
            "weekly_variety_rules": {
                "max_recipe_repetition": 2,  # Same recipe max 2x per week
                "min_cuisine_variety": 3,    # At least 3 different cuisines
                "vegetable_servings_per_day": 5,
                "fruit_servings_per_day": 3
            }
        }
    
    def get_edamam_compatible_constraints(self) -> Dict[str, any]:
        """
        Convert nutrition constraints to Edamam API compatible format
        """
        constraints = self.weekly_nutrition_constraints()
        
        # Convert to Edamam nutrient tags
        nutrient_ranges = {
            NutrientTag.ENERGY: {
                "min": self.tdee - constraints["daily_calorie_variance"],
                "max": self.tdee + constraints["daily_calorie_variance"]
            },
            NutrientTag.PROCNT: {
                "min": constraints["weekly_macro_targets"]["protein_grams_per_day"] * 0.9,
                "max": constraints["weekly_macro_targets"]["protein_grams_per_day"] * 1.1
            },
            NutrientTag.FAT: {
                "min": constraints["weekly_macro_targets"]["fat_grams_per_day"] * 0.9,
                "max": constraints["weekly_macro_targets"]["fat_grams_per_day"] * 1.1
            },
            NutrientTag.FIBTG: {"min": 25},  # Minimum fiber
            NutrientTag.NA: {"max": constraints["hydration_requirements"]["sodium_mg"]},
            NutrientTag.POTASSIUM: {"min": constraints["hydration_requirements"]["potassium_mg"]},
            NutrientTag.CALCIUM: {"min": constraints["hydration_requirements"]["calcium_mg"]},
            NutrientTag.MG: {"min": constraints["hydration_requirements"]["magnesium_mg"]}
        }
        
        # Add sport-specific nutrient emphasis
        priority_nutrients = self.priority_micronutrients_by_sport()
        for nutrient in priority_nutrients:
            if hasattr(NutrientTag, nutrient) and nutrient not in nutrient_ranges:
                # Add minimum requirements for priority nutrients
                nutrient_ranges[getattr(NutrientTag, nutrient)] = {"min": 0.1}
        
        return {
            "size": 7,  # 7-day plan
            "nutrient_ranges": nutrient_ranges,
            "meals_per_day": constraints["meals_per_day"],
            "variety_rules": constraints["weekly_variety_rules"],
            "meal_timing": constraints["meal_timing"]
        }
    
    
    

                
    