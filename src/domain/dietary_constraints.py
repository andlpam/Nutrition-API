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
        
                