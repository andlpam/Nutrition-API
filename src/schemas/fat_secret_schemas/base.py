from pydantic import BaseModel, field_validator, Field, ConfigDict, HttpUrl, Dec
from typing import TypeVar, Generic, List, Any, Optional, Annotated
from decimal import Decimal
from enums import MetricServingUnit, FoodPreferences, ValuesFatSecret, FoodTypeFatSecret


class BaseModelConfig(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        extra="ignore",
        strict=False
    )

class BaseFood(BaseModelConfig):
    food_id: int
    food_name: str
    food_type : FoodTypeFatSecret
    food_url : HttpUrl

class Serving(BaseModelConfig):
    # Core serving identifiers
    serving_id: int
    serving_description: str
    serving_url : Optional[HttpUrl] 
    
    # Measurement fields
    metric_serving_amount: Optional[Decimal] = None
    metric_serving_unit: Optional[MetricServingUnit] = None
    number_of_units: Optional[Decimal]
    measurement_description : Optional[str]
    
    # Core macronutrients and calories
    calories: Optional[Decimal]
    carbohydrate: Optional[Decimal]
    protein: Optional[Decimal]
    fat: Optional[Decimal] 

    # Example of other nutrients
    saturated_fat: Optional[Decimal] = None
    polyunsaturated_fat: Optional[Decimal] = None
    monounsaturated_fat: Optional[Decimal] = None
    trans_fat: Optional[Decimal] = None
    cholesterol: Optional[Decimal] = None
    sodium: Optional[Decimal] = None
    potassium: Optional[Decimal] = None
    fiber: Optional[Decimal] = None
    sugar: Optional[Decimal] = None
    added_sugars: Optional[Decimal] = None
    
    
    # Vitamin and Mineral examples
    vitamin_a : Optional[Decimal] = None
    vitamin_c : Optional[Decimal] = None
    vitamin_d : Optional[Decimal] = None
    calcium: Optional[Decimal] = None
    iron: Optional[Decimal] = None

class Servings(BaseModelConfig):
    serving : List[Serving] = []
class FoodImage(BaseModelConfig):
    image_url : HttpUrl
    image_type : int

class FoodImages(BaseModelConfig):
    food_image : List[FoodImage] = []

class FoodSubCategories(BaseModelConfig):
    food_sub_category : List[str]
    
class PreferenceOrAllergen(BaseModelConfig):
    id_ : Annotated[int, Field(alias="id")]
    name : FoodPreferences
    value : ValuesFatSecret

class Preferences(BaseModelConfig):
    preference : List[PreferenceOrAllergen]

class PaginatedResponse(BaseModelConfig):
    page_number: int
    max_results: int
    total_results: int

class Allergens(BaseModelConfig):
    allergen : List[PreferenceOrAllergen] = []

class FoodAttributes(BaseModelConfig):
    allergens : Allergens
    preferences : Preferences
    

