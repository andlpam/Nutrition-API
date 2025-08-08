from pydantic import BaseModel, ConfigDict, Field, PositiveInt, HttpUrl, RootModel, model_validator, ValidationError
from typing import Dict, Optional, List, Annotated, Union, Type
from enums import  HealthLabel, DietLabel, CautionLabel, CuisineType, MealType, DishType, NutrientTag
import json

def transform_alias(value:str) -> str:
    
    if "_" in value:
        value = value.replace("_", "-")
    if "." in value:
        value = value.replace(".", "-")
    return value.lower()

class BaseModelConfig(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        extra="forbid",
        strict=False
       )

class HealthPredicate(BaseModelConfig):
    health: List[HealthLabel]

class DietPredicate(BaseModelConfig):
    diet: List[DietLabel]
    
class CautionPredicate(BaseModelConfig):
    caution: List[CautionLabel]

class CuisinePredicate(BaseModelConfig):
    cuisine: List[CuisineType]
    
class MealPredicate(BaseModelConfig):
    meal: List[MealType]

class DishPredicate(BaseModelConfig):
    dish: List[DishType]
    
class OnlyDishPredicate(BaseModelConfig):
    only_dish: Annotated[List[DishType], Field(alias="only-dish")]

class SourcePredicate(BaseModelConfig):
    source: List[str]

class SourceNamePredicate(BaseModelConfig):
    source_name: Annotated[List[str], Field(alias="source-name")]

class AllPredicate(BaseModelConfig):
    all: List["Predicate"]
    
class AnyPredicate(BaseModelConfig):
    any: List["Predicate"]

class NotPredicate(BaseModelConfig):
    not_: "Predicate" = Field(alias="not")

class WhenClause(BaseModelConfig):
    condition: "Predicate"
    require: "Predicate"

class WhenPredicate(BaseModelConfig):
    when: WhenClause
    
PREDICATE_MAP : Dict[str, Type[BaseModel]] = {
    'health' : HealthPredicate,
    'diet': DietPredicate,
    'caution': CautionPredicate,
    'cuisine': CuisinePredicate,
    'meal': MealPredicate,
    'dish': DishPredicate,
    'only-dish': OnlyDishPredicate,
    'source': SourcePredicate,
    'source-name': SourceNamePredicate,
    'all': AllPredicate,
    'any': AnyPredicate,
    'not': NotPredicate,
    'when': WhenPredicate,
}

PredicateUnion = Union[HealthPredicate, DietPredicate,
    CautionPredicate,CuisinePredicate,MealPredicate, DishPredicate,
    OnlyDishPredicate,SourcePredicate,SourceNamePredicate,AllPredicate,AnyPredicate,NotPredicate,WhenPredicate
]

class Predicate(RootModel[PredicateUnion]):
    @model_validator(mode='before')
    @classmethod
    def determine_predicate(cls,data):
        if not isinstance(data, dict) or len(data) != 1:
            raise ValueError('Predicate input must be a dictionary or a single key')
        
        key = next(iter(data))
        
        model_class = PREDICATE_MAP.get(key)
        if model_class is None:
            raise ValueError(f'Unknown predicate key: {model_class}')
        return model_class.model_validate(data)

class Range(BaseModelConfig):
    max : Optional[float] = None
    min : Optional[float] = None

class Section(BaseModelConfig):
    """A section of a meal plan, which can contain other sections."""
    accept : Optional[Predicate] = None
    fit : Optional[Dict[NutrientTag, Range]] = None
    exclude : Optional[List[HttpUrl]] = None
    sections : Optional[Dict[str, "Section"]] = None



Section.model_rebuild()
AllPredicate.model_rebuild()
AnyPredicate.model_rebuild()
NotPredicate.model_rebuild()
WhenClause.model_rebuild()


class Plan(BaseModelConfig):
    accept : Optional[Predicate] = None
    fit : Optional[Dict[NutrientTag, Range]] = None
    exclude : Optional[List[HttpUrl]] = None
    sections : Optional[Dict[str, Section]] = None

class MealPlanRequest(BaseModelConfig):
    size: PositiveInt
    plan: Plan
    