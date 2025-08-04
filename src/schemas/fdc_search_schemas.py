from pydantic import BaseModel, ConfigDict, Field, BeforeValidator, PositiveInt
from pydantic.alias_generators import to_snake
from typing import Annotated, Optional, Any, List
from enum import Enum
class FoodDataType(str, Enum):
    BF = "Branded"
    SRLF = "SR Legacy"

def to_string(v: Any) -> str :
    return str(v)

class BaseModelConfig(BaseModel):
    model_config = ConfigDict(
        extra="ignore",
        alias_generator=to_snake,
        strict=True,
        populate_by_name=True
        )

class Nutrient(BaseModelConfig):
    nutrient_id : Annotated[str, BeforeValidator(to_string), Field(max_length=10, validation_alias="number")]
    name : Annotated[str, Field(max_length=30)]
    amount : float
    unit_name : Annotated[str, Field(max_length=5)]
    derivation_code : Annotated[str, Field(max_length=5)]

class Food(BaseModelConfig):
    fdc_id : Annotated[str, BeforeValidator(to_string), Field(max_length=13)]
    data_type : FoodDataType
    description : str
    food_code : Optional[str]
    food_nutrients : List[Nutrient] = []
    ingredients : Optional[str] = None
    scientific_name : Optional[str] = None
    brand_owner : Optional[str] = None
    additional_descriptions : Optional[str]
    score : Annotated[int, Field(ge=0, le=10, validation_alias="score")]
    
class SearchResult(BaseModelConfig):
    total_hits: int
    total_pages: PositiveInt
    current_page: Annotated[PositiveInt, Field(max_length=total_pages)]
    foods: List[Food] = []
    

    
    
    
    