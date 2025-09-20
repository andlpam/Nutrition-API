from typing import List, Optional, Dict, Any
from server.schemas.user_schemas import UserParametersInput
from server.schemas.enums import DietaryApproach, CuisineType, MealTypeSectionEdamam as MealType, MealTypeEdamam, DietLabel as MealTypeDiet, LabelsForAllergens, LabelsForIntolerances, LabelsForPreferencesOrDislikes, DishType
from server.schemas.mappings import CountryCuisineMap as country_cuisine_map, EthnicityCuisineMap as ethnicity_cuisine_map
class DietaryProfile:
    """
    Adding constraints based on user eating life-style
    Edamam needs caution labels, cuisinetypes, types of meal diets, health labels
    So the json we want to export is 
    any :
    all :
    not :
    when :
    """
    
    def __init__(self,user_information : UserParametersInput):
        self.user_information = user_information
    
    def get_dietary_approaches_characteristics(self) -> Dict[str, List[Any]]:
      #basic health labels first  
        health_labels = []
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
            
            #If the user does not have a rigid diet approach and just wants to eat better
            case _:
                health_labels.append(LabelsForPreferencesOrDislikes.NO_OIL_ADDED)
        
        return {
            "health": health_labels,
            "diet": diet_labels,
            **self.get_user_cuisine_types()
        }
    #User has to have min 2 cuisine types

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
        
        # Ensure minimum of 3 cuisine types as required
        if len(cuisine_types) < 3:
            # If less than 3, add some popular cuisines based on dietarty approach
            default_cuisines = []
            match self.user_information.dietary_approach:
                case DietaryApproach.VEGAN:
                    default_cuisines = [CuisineType.MIDDLE_EASTERN, CuisineType.INDIAN, CuisineType.MEDITERRANEAN, CuisineType.MEXICAN]
                case DietaryApproach.VEGETARIAN:
                    default_cuisines = [CuisineType.MEDITERRANEAN, CuisineType.INDIAN, CuisineType.ITALIAN, CuisineType.MEXICAN]
                case DietaryApproach.PESCATARIAN:
                    default_cuisines = [CuisineType.MEDITERRANEAN, CuisineType.JAPANESE, CuisineType.SOUTHEAST_ASIAN, CuisineType.NORDIC]
                case DietaryApproach.MEDITERRANEAN:
                    default_cuisines = [CuisineType.MEDITERRANEAN, CuisineType.ITALIAN, CuisineType.GREEK, CuisineType.MIDDLE_EASTERN]
                case DietaryApproach.KETO_FRIENDLY:
                    default_cuisines = [CuisineType.AMERICAN, CuisineType.MEDITERRANEAN, CuisineType.FRENCH, CuisineType.GREEK]
                case DietaryApproach.DASH:
                    default_cuisines = [CuisineType.MEDITERRANEAN, CuisineType.JAPANESE, CuisineType.GREEK, CuisineType.SOUTH_EAST_ASIAN]
                case DietaryApproach.KOSHER:
                    default_cuisines = [CuisineType.KOSHER, CuisineType.MIDDLE_EASTERN]
                case DietaryApproach.PALEO:
                    default_cuisines = [CuisineType.AMERICAN, CuisineType.MEDITERRANEAN, CuisineType.GREEK, CuisineType.SOUTH_EAST_ASIAN]
                case DietaryApproach.PLANT_BASED:
                    default_cuisines = [CuisineType.MEDITERRANEAN, CuisineType.INDIAN, CuisineType.MEXICAN, CuisineType.MIDDLE_EASTERN]
                case _:
                    default_cuisines = [CuisineType.MEDITERRANEAN, CuisineType.ITALIAN, CuisineType.AMERICAN, CuisineType.MEXICAN]
            for default_cuisine in default_cuisines:
                if default_cuisine not in cuisine_types:
                    cuisine_types.append(default_cuisine)
                    #Some can't be 3
                    if len(cuisine_types) >= 3:
                        break
        
        return {
            "cuisine": cuisine_types
        }
    
    def get_meal_type_constraints(self) -> Dict[str, Any]:
        cuisine_types = self.get_user_cuisine_types()
        diet_labels = self.get_dietary_approaches_characteristics()
        dish_type = "dish"
        meal = "meal"
        lunch_dinner_template = {
            MealType.STARTER: {dish_type: [DishType.STARTER, DishType.SOUPS]},
            MealType.MAIN: {
                dish_type: [#DishType.ALCOHOL_COCKTAIL,
                            #DishType.CONDIMENTS_AND_SAUCES,
                            #DishType.EGGS,
                            DishType.SANDWICHES,
                            DishType.PASTA,
                            DishType.PIZZA,
                            DishType.SALAD,
                            DishType.SANDWICHES,
                            #DishType.PIES_AND_TARTS, 
                           # DishType.DRINKS,
                            #DishType.SIDE_DISHES,
                            DishType.SEAFOOD, 
                            DishType.SPECIAL_OCCASIONS]
            },
            MealType.DESSERT: {
                dish_type: [DishType.DESSERTS, 
                            DishType.ICE_CREAM_AND_CUSTARD] 
                            #DishType.BISCUITS_AND_COOKIES, 
                            #DishType.SWEETS],
            },
           meal : [MealTypeEdamam.LUNCH_OR_DINNER]
        }
        breakfast_template = {
            dish_type: [DishType.BREAD,
                        DishType.CEREAL,
                        DishType.EGGS,
                        DishType.PANCAKES,
                        #DishType.DRINKS,
                        DishType.PASTRY,
                        DishType.DRINKS],
           meal : [MealTypeEdamam.BREAKFAST]
        }
        snacks_template = {
            dish_type: [DishType.BISCUITS_AND_COOKIES,
                        DishType.SWEETS,
                        DishType.PIES_AND_TARTS,
                        DishType.PIZZA,
                        DishType.SANDWICHES,
                        DishType.DESSERTS,
                        ],
            meal : [MealTypeEdamam.SNACK]
        }
        
        return {
            "meals_template": {
                MealType.BREAKFAST: breakfast_template,
                MealType.LUNCH: lunch_dinner_template,
                MealType.DINNER: lunch_dinner_template,
                MealType.SNACK: snacks_template
            },
            **cuisine_types,
            **diet_labels
        }