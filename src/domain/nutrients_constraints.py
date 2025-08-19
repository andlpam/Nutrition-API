from unittest import case
from ..db.models import User, NutriPlan
from typing import List, Dict, Optional, Tuple, Any
from .tdee_calculator import TDEECalculator
from ..schemas.enums import CuisineType, UserEthnicity, UserObjective, TrainingTypes, NutrientTag, HealthLabel, DietLabel, MealTypeSectionEdamam
from datetime import datetime, timedelta

"""
Conjunto de regras heuristicas dos primeiros planos nutricionais 
"""
kcal_of_protein = 4
kcal_of_carbs = 4
kcal_of_fats = 9
class NutrientsConstraints:
    def __init__(self, user_information: User):
        self.user_information = user_information
        self.tdee = TDEECalculator(self.user_information).calculate_tdee()

    @classmethod
    def daily_macro_distribution(cls) -> Dict[str, Optional[float]]:
        """
        Calculate the macro distribution based on user information and TDEE.
        The rule is to make sure the person gets first all the necessary proteins
        Ideally we want 50% carbs, 25% protein, 12.5% fats, 6.25% fruits, 6.25% vegetables
        """
        
        macro_nutrients_params = {
            "protein_g": None,
            "carbs_g": None,
            "fat_g": None,
            "fiber_g": None,
            "trans_fat_g": None,
            "monounsaturated_fat_g": None,
            "polyunsaturated_fat_g": None,
            "saturated_fat_g": None,
            "water_ml": None,
            "sugars_g": None,
            "added_sugar_g": None,
            "carbs_net_g": None
        }

        match cls.user_information.training_type:
            case TrainingTypes.STRENGTH:
                macro_nutrients_params['protein_g'] = 0.25 * cls.tdee / kcal_of_protein
                macro_nutrients_params['carbs_g'] = 0.5 * cls.tdee / kcal_of_carbs
                macro_nutrients_params['fat_g'] = 0.25 * cls.tdee / kcal_of_fats
            case TrainingTypes.EXPLOSIVE:
                macro_nutrients_params['protein_g'] = 0.20 * cls.tdee / kcal_of_protein
                macro_nutrients_params['carbs_g'] = 0.6 * cls.tdee / kcal_of_carbs #3 to 7 g *bodyweight
                macro_nutrients_params['fat_g'] = 0.20 * cls.tdee / kcal_of_fats
            case TrainingTypes.ENDURANCE:
                macro_nutrients_params['protein_g'] = 0.15 * cls.tdee / kcal_of_protein
                macro_nutrients_params['carbs_g'] = 0.65 * cls.tdee / kcal_of_carbs #6 to 10 g *bodyweight
                macro_nutrients_params['fat_g'] = 0.20 * cls.tdee / kcal_of_fats
            case _:
                macro_nutrients_params['protein_g'] = 0.25 * cls.tdee / kcal_of_protein
                macro_nutrients_params['carbs_g'] = 0.45 * cls.tdee / kcal_of_carbs
                macro_nutrients_params['fat_g'] = 0.30 * cls.tdee / kcal_of_fats
        return macro_nutrients_params
    
    @classmethod
    def daily_micro_distribution(self) -> Dict[str, float]:
        
        return {"vitamins": {
                    "vitamin_a": 900,  # in micrograms
                    "vitamin_c": 90,   # in milligrams
                    "vitamin_d": 20,   # in micrograms
                    "vitamin_e": 15,   # in milligrams
                    "vitamin_k": 120   # in micrograms
                },
                "minerals": {
                    "iron": 18,        # in milligrams
                    "zinc": 11         # in milligrams
                }
                }
    @classmethod
    def meals_per_day_frequency(self) -> int:
        """
        Determine optimal meal frequency based on training type and objectives
        """
        base_meals = 4  # breakfast, lunch, dinner, snack

        match self.user_information.training_type:
            case TrainingTypes.STRENGTH:
                # Strength athletes benefit from frequent protein intake
                return 6  # 3 main meals + post workout + 1 pre workout + snack
            case TrainingTypes.EXPLOSIVE:
                # Need consistent energy for power output
                return 5  # 3 main meals + 1 pre workout + 1 post workout
            case TrainingTypes.ENDURANCE:
                # Higher caloric needs, frequent refueling
                return 6  # 3 main meals + 3 snacks
            case _: 
                return base_meals
    @classmethod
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
    
    def pre_workout_athletes(self) -> Dict[str, Any]:
        
        match self.user_information.training_type:
            case TrainingTypes.STRENGTH:
                return {
                    "diet_labels": [DietLabel.LOW_FAT],
                    "total_carbs_g": [self.user_information.weight, self.user_information.weight * 2],
                    "total_protein_g": {"interval": [20, 40], "total_leucine_g": [2.5, 3.5]},
                    "total_fat_g": None,
                    "total_fiber_g": None,
                    "focus": "moderate_carbs_protein",
            },
            
            case TrainingTypes.EXPLOSIVE:
                return {
                    "diet_labels": [DietLabel.LOW_FAT],
                    "total_carbs_g": [self.user_information.weight*2, self.user_information.weight * 3],
                    "total_protein_g": {"interval": [self.user_information.weight*0.15, self.user_information.weight*0.25], "total_leucine_g": [2.5, 3.0]},
                    "total_fat_g": None,
                    "total_fiber_g": None,
                    "focus": "high_carbs_moderate_protein",
            },

            case TrainingTypes.ENDURANCE:
                return {
                "diet_labels": [DietLabel.LOW_FAT],
                "total_carbs_g": [self.user_information.weight * 3, self.user_information.weight * 4],
                "total_protein_g": {"interval": [self.user_information.weight * 0.05, self.user_information.weight * 0.10]},
                "total_fat_g": None,
                "total_fiber_g": None,
                "focus": "high_carbs_low_fat_low_fiber",
            }
            case _:
                return {} #No training so no need for a pre-workout plan

    def post_workout_athletes(self) -> Dict[str, Any]:
        
        match self.user_information.training_type:
            case TrainingTypes.STRENGTH:
                return {
                    "diet_labels": [DietLabel.HIGH_PROTEIN, DietLabel.LOW_FAT],
                    "total_protein_g": {"interval": [20, 40], "total_leucine_g": [2.5, 3.5]},
                    "total_carbs_g": [self.user_information.weight*0.5, self.user_information.weight],  # 1:1 ratio
                    "total_fat_g": None,
                    "total_fiber_g": None,
                    "focus": "high_protein_moderate_carbs",
                }

            case TrainingTypes.EXPLOSIVE:
                return {
                    "diet_labels": [DietLabel.HIGH_PROTEIN, DietLabel.LOW_FAT],
                    "total_protein_g": {"interval": [self.user_information.weight*0.25, self.user_information.weight*0.3], "total_leucine_g": [2.5, 3.0]},
                    "total_carbs_g": ["total_protein_g" * 3],
                    "total_fat_g": None,
                    "total_fiber_g": None,
                    "focus": "carbs_protein_3to1_ratio",
                }

            case TrainingTypes.ENDURANCE:
                return {
                    "diet_labels": [DietLabel.LOW_FAT],
                    "total_carbs_g": [self.user_information.weight*3, self.user_information.weight * 4],
                    "total_protein_g": {"interval": [self.user_information.weight*0.05, self.user_information.weight*0.1], "total_leucine_g": [2.5, 3.0]},
                    "total_fat_g": None,
                    "total_fiber_g": None,
                    "focus": "carbs_protein_4to1_ratio",
                }

            case _:
                return {} #No training so no need for a post-workout plan

    def meal_timing_strategy(self) -> Dict[str, Dict[str, Any]]:
        """
        Define meal timing based on training type for optimal performance
        """
        base_timing = {
            MealTypeSectionEdamam.BREAKFAST: {"time": "07:00-9:30", "focus": "balanced_start"},
            MealTypeSectionEdamam.LUNCH: {"time": "12:00-14:00", "focus": "sustained_energy"},
            MealTypeSectionEdamam.DINNER: {"time": "19:00-21:00", "focus": "recovery"},
            MealTypeSectionEdamam.SNACKS: {"time": "10:00-11:30, 15:00-17:30", "focus": "refueling"},
        }

        focus_pre_workout = {"focus": "max glucose storage"}
        focus_post_workout = {"focus": "refill glycogen stores and promote muscle protein synthesis"}

        match self.user_information.training_type:

            case TrainingTypes.STRENGTH:return {
                "pre_workout": {
                    "time": "1-2h before training",
                    **focus_pre_workout
                },
                "post_workout": {
                    "time": "within 2hours of training",
                    **focus_post_workout
                },
                **base_timing,
                
            },
            case TrainingTypes.EXPLOSIVE: return {
                "pre_workout": {
                    "time": "2-3h before training",
                    **focus_pre_workout
                },
                "post_workout": {
                    "time": "within 60min after training",
                    **focus_post_workout
                },
                **base_timing
            },
            case TrainingTypes.ENDURANCE: return {
                "pre_workout": {
                    "time": "3-4h before training",
                    **focus_pre_workout
                },
                "post_workout": {
                    "time": "within 30min after training",
                    **focus_post_workout
                },
                **base_timing
            }
            
            case _:
                return {} #No training so no need for a post-workout plan

    #Tenho que fazer uma funcao para estabeleecer os limites dos micronutrientes que o user precisa
    
    def daily_variety_rules(self) -> Dict[str, Any]:
        """
        Define daily variety rules for the nutrition plan
        """
        return {
            "max_recipe_repetition": 2,  # Same recipe max 2x per week
            "min_cuisine_variety": 3,
            "max_cuisine_variety": 5,  # At least 3 different cuisines
            "vegetable_servings_per_day": 2,
            "fruit_servings_per_day": 2
        }
    
    def meal_calorie_distribution(self) -> Dict[str, float]:
        """
        Define meal calorie distribution throughout the day based on training type
        Returns percentage distribution for each meal
        """
        base_distribution = {
            "breakfast": 0.25,    # 25% of daily calories
            "lunch": 0.35,        # 35% of daily calories
            "dinner": 0.30,       # 30% of daily calories
            "snacks": 0.10        # 10% for snacks/additional meals
        }
        
        # Adjust distribution based on training type
        match self.user_information.training_type:
            case TrainingTypes.STRENGTH:
                # More protein emphasis post-workout, balanced throughout day
                return {
                    "breakfast": 0.25,
                    "lunch": 0.30,
                    "dinner": 0.35,    # Higher dinner for recovery
                    "snacks": 0.10
                }
            case TrainingTypes.EXPLOSIVE:
                # Higher pre-workout fuel, good recovery meal
                return {
                    "breakfast": 0.30,    # More morning fuel
                    "lunch": 0.35,
                    "dinner": 0.25,
                    "snacks": 0.10
                }
            case TrainingTypes.ENDURANCE:
                # More evenly distributed for sustained energy
                return {
                    "breakfast": 0.25,
                    "lunch": 0.30,
                    "dinner": 0.25,
                    "snacks": 0.20      # More frequent refueling
                }
            case _:
                return base_distribution

    def weekly_nutrition_constraints(self) -> Dict[str, Any]:
        """
        Define 7-day nutrition plan constraints
        """
        daily_macros = self.daily_macro_distribution()
        daily_micro = self.daily_micro_distribution()
        hydration = self.hydration_requirements()
        meals_per_day = self.meals_per_day_frequency()
        variety_rules = self.daily_variety_rules()
        meal_timing = self.meal_timing_strategy()
        meal_distribution = self.meal_calorie_distribution()
        
        return {
            "plan_duration_days": 7,
            "daily_calorie_target": self.tdee,
            "daily_calorie_variance": 150,  # Allow 150 cal variance per day
            "daily_macro_targets": daily_macros,
            "daily_micro_targets": daily_micro,
            "meals_per_day": meals_per_day,
            "hydration_requirements": hydration,
            "meal_distribution": meal_distribution,
            "meal_timing": meal_timing,
            "variety_rules": variety_rules
            
        }
    
    
    

                
    