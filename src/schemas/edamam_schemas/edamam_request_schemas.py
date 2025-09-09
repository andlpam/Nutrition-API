from decimal import Decimal
from .validators import val_health_labels
from pydantic import BaseModel, ConfigDict, Field, PositiveInt, HttpUrl, RootModel, model_validator, ValidationError, PositiveFloat, BeforeValidator
from typing import Dict, Optional, List, Annotated, Union, Type
from ..enums import DietLabel, CautionLabel, CuisineType, MealTypeEdamam, DishType, NutrientTag, UserSex, UserActivityEdamam, MealTypeSectionEdamam,DietaryApproach,LabelsForAllergens,LabelsForIntolerances,LabelsForPreferencesOrDislikes
import json
from ..rules_schemas import DecimalNumber
class BaseModelConfig(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        extra="ignore",
        strict=False
       )

class HealthPredicate(BaseModelConfig):
    health: Annotated[List[Union[DietaryApproach, LabelsForAllergens, LabelsForIntolerances, LabelsForPreferencesOrDislikes]], BeforeValidator(val_health_labels)]

class DietPredicate(BaseModelConfig):
    diet: List[DietLabel]
    
class CautionPredicate(BaseModelConfig):
    caution: List[CautionLabel]

class CuisinePredicate(BaseModelConfig):
    cuisine: List[CuisineType]
    
class MealPredicate(BaseModelConfig):
    meal: List[MealTypeEdamam]

class DishPredicate(BaseModelConfig):
    dish: List[DishType]
    
class OnlyDishPredicate(BaseModelConfig):
    only_dish: Annotated[List[DishType], Field(alias="only-dish")]

class SourcePredicate(BaseModelConfig):
    source: List[str]

class SourceNamePredicate(BaseModelConfig):
    source_name: Annotated[List[str], Field(alias="source-name")]

class AllPredicate(BaseModelConfig):
    all_: Annotated[List["Predicate"], Field(alias="all")]
    
class AnyPredicate(BaseModelConfig):
    any_: Annotated[List["Predicate"], Field(alias="any")]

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
    max : Optional[DecimalNumber] = None
    min : Optional[DecimalNumber] = None

class Section(BaseModelConfig):
    """A section of a meal plan, which can contain other sections."""
    accept : Optional[Predicate] = None
    fit : Optional[Dict[NutrientTag, Range]] = None
    exclude : Optional[List[HttpUrl]] = None
    sections : Optional[Dict[MealTypeSectionEdamam, "Section"]] = None



Section.model_rebuild()
AllPredicate.model_rebuild()
AnyPredicate.model_rebuild()
NotPredicate.model_rebuild()
WhenClause.model_rebuild()


class Plan(BaseModelConfig):
    accept : Optional[Predicate] = None
    fit : Optional[Dict[NutrientTag, Range]] = None
    exclude : Optional[List[HttpUrl]] = None
    sections : Optional[Dict[MealTypeSectionEdamam, Section]] = None

class Profile(BaseModelConfig):
    gender : UserSex
    height : Annotated[DecimalNumber, Field(description="Height in cm", max_digits=5, decimal_places=2)]
    weight : Annotated[DecimalNumber, Field(description="Weight in kg", max_digits=5, decimal_places=2)]
    age : Annotated[PositiveInt, Field(description="Age in years")]
    activity_level : Annotated[UserActivityEdamam, Field(description="Activity level", alias="activity-level")]

class MealPlanRequest(BaseModelConfig):
    size: PositiveInt
    plan: Plan
   # Unavailable right now
   # profile : Optional[Profile] = None 