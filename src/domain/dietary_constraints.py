from typing import List, Optional, Dict, Any
from ..db.models import User
from ..schemas.enums import CautionLabel, DietaryApproach, CuisineType, MealTypeSectionEdamam, MealTypeEdamam, DietLabel as MealTypeDiet, LabelsForAllergens, LabelsForIntolerances, LabelsForPreferencesOrDislikes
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
    def get_user_cuisine_types(self) -> Dict[str, List[CuisineType]]:
        
        # Mapping of countries to their associated cuisines
        country_cuisine_map = {
            "United States": CuisineType.AMERICAN,
            "Canada": CuisineType.AMERICAN,
            "United Kingdom": CuisineType.BRITISH,
            "England": CuisineType.BRITISH,
            "Scotland": CuisineType.BRITISH,
            "Wales": CuisineType.BRITISH,
            "France": CuisineType.FRENCH,
            "Italy": CuisineType.ITALIAN,
            "Greece": CuisineType.GREEK,
            "China": CuisineType.CHINESE,
            "Japan": CuisineType.JAPANESE,
            "Korea": CuisineType.KOREAN,
            "South Korea": CuisineType.KOREAN,
            "India": CuisineType.INDIAN,
            "Mexico": CuisineType.MEXICAN,
            "Spain": CuisineType.MEDITERRANEAN,
            "Portugal": CuisineType.MEDITERRANEAN,
            "Turkey": CuisineType.MEDITERRANEAN,
            "Brazil": CuisineType.SOUTH_AMERICAN,
            "Argentina": CuisineType.SOUTH_AMERICAN,
            "Colombia": CuisineType.SOUTH_AMERICAN,
            "Peru": CuisineType.SOUTH_AMERICAN,
            "Chile": CuisineType.SOUTH_AMERICAN,
            "Thailand": CuisineType.SOUTH_EAST_ASIAN,
            "Vietnam": CuisineType.SOUTH_EAST_ASIAN,
            "Malaysia": CuisineType.SOUTH_EAST_ASIAN,
            "Singapore": CuisineType.SOUTH_EAST_ASIAN,
            "Indonesia": CuisineType.SOUTH_EAST_ASIAN,
            "Philippines": CuisineType.SOUTH_EAST_ASIAN,
            "Jamaica": CuisineType.CARIBBEAN,
            "Cuba": CuisineType.CARIBBEAN,
            "Puerto Rico": CuisineType.CARIBBEAN,
            "Germany": CuisineType.CENTRAL_EUROPEAN,
            "Austria": CuisineType.CENTRAL_EUROPEAN,
            "Switzerland": CuisineType.CENTRAL_EUROPEAN,
            "Czech Republic": CuisineType.CENTRAL_EUROPEAN,
            "Poland": CuisineType.EASTERN_EUROPEAN,
            "Russia": CuisineType.EASTERN_EUROPEAN,
            "Ukraine": CuisineType.EASTERN_EUROPEAN,
            "Hungary": CuisineType.EASTERN_EUROPEAN,
            "Lebanon": CuisineType.MIDDLE_EASTERN,
            "Israel": CuisineType.MIDDLE_EASTERN,
            "Iran": CuisineType.MIDDLE_EASTERN,
            "Saudi Arabia": CuisineType.MIDDLE_EASTERN,
            "UAE": CuisineType.MIDDLE_EASTERN,
            "Norway": CuisineType.NORDIC,
            "Sweden": CuisineType.NORDIC,
            "Denmark": CuisineType.NORDIC,
            "Finland": CuisineType.NORDIC,
            "Iceland": CuisineType.NORDIC,
        }
        
        # Mapping of ethnicities to their associated cuisines
        ethnicity_cuisine_map = {
            "African Caribbean": CuisineType.CARIBBEAN,
            "Black African": CuisineType.WORLD,  # Using WORLD as a general category
            "Chinese": CuisineType.CHINESE,
            "Japanese": CuisineType.JAPANESE,
            "Middle Eastern": CuisineType.MIDDLE_EASTERN,
            "South Asian": CuisineType.INDIAN,
            "White European": CuisineType.MEDITERRANEAN,  # Default to Mediterranean for European
        }
        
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
        
                