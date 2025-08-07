from pydantic import BaseModel, field_validator, Field, ConfigDict
from typing import TypeVar, Generic, List, Any, Optional
from pydantic.generics import GenericModel


class BaseModelConfig(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        extra="ignore",
        strict=False
    )

class BaseFood(BaseModelConfig):
    food_id: int
    food_name: str

class BaseRecipe(BaseModelConfig):
    recipe_id: int
    recipe_name: str

class Serving(BaseModelConfig):
    # Core serving identifiers
    serving_id: int
    serving_description: str
    
    # Measurement fields
    metric_serving_amount: Optional[float]
    metric_serving_unit: Optional[str]
    
    # Core macronutrients and calories
    calories: Optional[float]
    carbohydrate: Optional[float]
    protein: Optional[float]
    fat: Optional[float]
    
    # Example of other nutrients
    saturated_fat: Optional[float]
    polyunsaturated_fat: Optional[float]
    monounsaturated_fat: Optional[float]
    trans_fat: Optional[float]
    cholesterol: Optional[float]
    sodium: Optional[float]
    potassium: Optional[float]
    fiber: Optional[float]
    sugar: Optional[float]
    
    # Vitamin and Mineral examples
    vitamin_a: Optional[float]
    vitamin_c: Optional[float]
    calcium: Optional[float]
    iron: Optional[float]

    @field_validator(
        'calories', 'carbohydrate', 'protein', 'fat', 
        'saturated_fat', 'polyunsaturated_fat', 'monounsaturated_fat', 
        'trans_fat', 'cholesterol', 'sodium', 'potassium', 'fiber', 'sugar',
        'vitamin_a', 'vitamin_c', 'calcium', 'iron', 'metric_serving_amount',
        mode='before'
    )
    @classmethod
    def coerce_str_to_float(cls, v: Any) -> Optional[float]:
        """Coerces string values from the API into floats."""
        if v is None or v == '':
            return None
        try:
            return float(v)
        except (ValueError, TypeError):
            # Handle cases where conversion is not possible, e.g., if API sends "N/A"
            return None
        

T = TypeVar('T')

class PaginatedResponse(GenericModel, Generic[T]):
    page_number: int
    max_results: int
    total_results: int

    @field_validator('page_number', 'max_results', 'total_results', mode='before')
    @classmethod
    def coerce_str_to_int(cls, v: Any) -> int:
        """Coerces pagination fields, often sent as strings, to integers."""
        if v is None:
            # Or raise an error if these fields are considered mandatory
            return 0 
        try:
            return int(v)
        except (ValueError, TypeError):
            return 0