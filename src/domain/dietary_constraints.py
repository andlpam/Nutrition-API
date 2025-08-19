from typing import List, Optional, Dict, Any
from ..db.models import User
from ..schemas.enums import CautionLabel, DietaryApproach, CuisineType, MealTypeSectionEdamam as MealType, MealTypeEdamam, DietLabel as MealTypeDiet, LabelsForAllergens, LabelsForIntolerances, LabelsForPreferencesOrDislikes, DishType
from ..schemas.mappings import CountryCuisineMap as country_cuisine_map, EthnicityCuisineMap as ethnicity_cuisine_map
class DietaryConstraints:
    """
    Adding constraints based on user eating life-style
    Edamam needs caution labels, cuisinetypes, types of meal diets, health labels
    So the json we want to export is 
    any :
    all :
    not :
    when :
    """
    
    def __init__(self,user_information : User):
        self.user_information = user_information
    
    @classmethod
    def get_dietary_approaches_characteristics(self) -> Dict[str, List[Any]]:
      #basic health labels first  
        health_labels = [LabelsForPreferencesOrDislikes.NO_OIL_ADDED, LabelsForPreferencesOrDislikes.SUGAR_CONSCIOUS, LabelsForPreferencesOrDislikes.IMMUNO_SUPPORTIVE]
        diet_labels = []
      
        match self.user_information.dietary_approach:
            case DietaryApproach.VEGAN:
              health_labels.extend([DietaryApproach.VEGAN, 
                                    LabelsForPreferencesOrDislikes.DAIRY_FREE, 
                                    LabelsForPreferencesOrDislikes.MILK_FREE,
                                    LabelsForPreferencesOrDislikes.EGG_FREE,
                                    LabelsForPreferencesOrDislikes.FISH_FREE,
                                    LabelsForPreferencesOrDislikes.SHELLFISH_FREE,
                                    LabelsForPreferencesOrDislikes.CRUSTACEAN_FREE,
                                    LabelsForPreferencesOrDislikes.MOLLUSK_FREE,
                                    LabelsForPreferencesOrDislikes.PORK_FREE,
                                    LabelsForPreferencesOrDislikes.RED_MEAT_FREE])
            case DietaryApproach.VEGETARIAN:
                health_labels.extend([DietaryApproach.VEGETARIAN,
                                      LabelsForPreferencesOrDislikes.FISH_FREE,
                                      LabelsForPreferencesOrDislikes.SHELLFISH_FREE,
                                      LabelsForPreferencesOrDislikes.CRUSTACEAN_FREE,
                                      LabelsForPreferencesOrDislikes.MOLLUSK_FREE,
                                      LabelsForPreferencesOrDislikes.PORK_FREE,
                                      LabelsForPreferencesOrDislikes.RED_MEAT_FREE])
            case DietaryApproach.PESCATARIAN:
                health_labels.extend([DietaryApproach.PESCATARIAN,
                                      LabelsForPreferencesOrDislikes.RED_MEAT_FREE,
                                      LabelsForPreferencesOrDislikes.PORK_FREE])
            case DietaryApproach.MEDITERRANEAN:
                health_labels.extend([DietaryApproach.MEDITERRANEAN])
                """
                Perguntar ao utilizar se vai comer red meat, pork 
                """
            case DietaryApproach.KETO_FRIENDLY:
                health_labels.extend([DietaryApproach.KETO_FRIENDLY,
                                      LabelsForPreferencesOrDislikes.LOW_SUGAR])
            case DietaryApproach.DASH:
                health_labels.append(DietaryApproach.DASH)
                diet_labels.append(MealTypeDiet.LOW_SODIUM)
            case DietaryApproach.PALEO:
                health_labels.extend([DietaryApproach.PALEO,
                                      LabelsForIntolerances.MILK_FREE,
                                      LabelsForIntolerances.GLUTEN_FREE,
                                      LabelsForIntolerances.WHEAT_FREE,
                                      LabelsForAllergens.SOY_FREE,
                                      LabelsForAllergens.PEANUT_FREE,
                                      LabelsForAllergens.LUPINE_FREE,
                                      LabelsForPreferencesOrDislikes.LOW_SUGAR,
                                    ])
            case DietaryApproach.PLANT_BASED:
                health_labels.append(DietaryApproach.PLANT_BASED)
            
            case _:
                raise ValueError("Please provide a valid dietary approach.")

        return {
            "health_labels": health_labels,
            "diet_labels": diet_labels
        }
    #User has to have min 2 cuisine types
    @classmethod
    def get_user_cuisine_types(self) -> Dict[str, List[CuisineType]]:
       
          
        cuisine_types = []
        
        # Step 1: Add cuisine based on living country
        if self.user_information.living_country:
            country_cuisine = country_cuisine_map.get(self.user_information.living_country)
            if country_cuisine:
                cuisine_types.append(country_cuisine)
        
        # Step 2: Add cuisine based on ethnicity if different from living country
        if self.user_information.ethnicity:
            ethnicity_cuisine = ethnicity_cuisine_map.get(self.user_information.ethnicity)
            if ethnicity_cuisine and ethnicity_cuisine not in cuisine_types:
                cuisine_types.append(ethnicity_cuisine)
        
        # Ensure minimum of 2 cuisine types as required
        if len(cuisine_types) < 2:
            # Add some default popular cuisines if we don't have enough
            default_cuisines = [CuisineType.MEDITERRANEAN, CuisineType.ASIAN, CuisineType.AMERICAN, CuisineType.ITALIAN]
            for default_cuisine in default_cuisines:
                if default_cuisine not in cuisine_types:
                    cuisine_types.append(default_cuisine)
                    if len(cuisine_types) >= 2:
                        break
        
        return {
            "cuisine_types": cuisine_types
        }
        
"""
    The json of this needs to be something like this
{
    "meal_type": {
        "breakfast": {
            "dish-types" : [],
            "diet_labels": [],
            ""
        }
    },
    "diet_labels": [],
    "cuisine_types": []
}

"""
    def get_meal_type_constraints(self) -> Dict[str, Any]:
        cuisine_types = self.get_user_cuisine_types()
        diet_labels = self.get_dietary_approaches_characteristics()
        dish_type = "dish-types"
        lunch_dinner_template = {
            MealType.STARTER: {dish_type: [DishType.STARTER, DishType.SOUPS]},
            MealType.MAIN: {
                dish_type: [DishType.ALCOHOL_COCKTAIL,
                            DishType.CONDIMENTS_AND_SAUCES,
                            DishType.EGGS,
                            DishType.SANDWICHES,
                            DishType.PASTA,
                            DishType.PIZZA,
                            DishType.SALADS,
                            DishType.SANDWICHES,
                            DishType.PIES_AND_TARTS, 
                            DishType.DRINKS,
                            DishType.SIDE_DISHES,
                            DishType.SEAFOOD, 
                            DishType.SPECIAL_OCCASIONS]
            },
            MealType.DESSERT: {
                dish_type: [DishType.DESSERT, 
                            DishType.ICE_CREAM_AND_CUSTARD, 
                            DishType.BISCUITS_AND_COOKIES, 
                            DishType.SWEETS]
            },
        }
        breakfast_snacks_template = {
            dish_type: [DishType.BISCUITS_AND_COOKIES,
                        DishType.BREAD,
                        DishType.CEREALS,
                        DishType.EGGS,
                        DishType.PANCAKES,
                        DishType.DRINKS,
                        DishType.PASTRY,
                        DishType.PRESERVE]
        }
        
        return {
            "meals_template": {
                MealType.BREAKFAST: breakfast_snacks_template,
                MealType.LUNCH: lunch_dinner_template,
                MealType.DINNER: lunch_dinner_template,
                MealType.SNACK: breakfast_snacks_template
            },
            **cuisine_types,
            **diet_labels
        }