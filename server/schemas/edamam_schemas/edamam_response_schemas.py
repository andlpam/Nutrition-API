from pydantic import BaseModel, Field, ConfigDict, HttpUrl, model_validator, RootModel, PositiveInt, NonNegativeInt, BeforeValidator
from typing import Annotated, List, Optional, Dict, Any, Union
from ..enums import MealTypeEdamam, ResponseStatusEdamam, ImageSizesEdamam, ImageMeasurementsEdamam, DietLabel,CautionLabel, CuisineType, DishType, MetricServingUnit, Co2EmissionsEdamam, MealTypeSectionEdamam, DietaryApproach, LabelsForPreferencesOrDislikes, LabelsForIntolerances, LabelsForAllergens
from decimal import Decimal
from .edamam_request_schemas import Section
from ..fat_secret_schemas.foods import FoodDetails
from .validators import val_metric_serving_unit
class ResponseBaseModel(BaseModel):
    model_config = ConfigDict(strict=False,
                              populate_by_name=True,
                              extra="ignore")
    

class RecipeImages(ResponseBaseModel):
    url : Optional[HttpUrl] = None
    width : Optional[ImageMeasurementsEdamam] = None
    height : Optional[ImageMeasurementsEdamam] = None
    
    @model_validator(mode="after")
    def validate_image_dimensions(self) -> "RecipeImages":
        if self.width is not None and self.height is not None and self.width != self.height:
            raise ValueError("The image must have equal dimensions/")
        return self
class NutrientInfo(ResponseBaseModel):
    label : Optional[str] = None
    quantity : Optional[float] = None
    unit : Annotated[Optional[MetricServingUnit], BeforeValidator(val_metric_serving_unit)] = None

class DigestEntry(ResponseBaseModel):
    label : Optional[str] = None
    tag : Optional[str] = None
    schema_org_tag : Annotated[Optional[str], Field(alias=("schemaOrgTag"))] = None
    total : Optional[float] = None
    has_rdi : Annotated[Optional[bool], Field(alias=("hasRdi"))] = None
    daily : Annotated[Optional[float], Field(alias=("daily"))] = None
    unit : Annotated[Optional[MetricServingUnit], BeforeValidator(val_metric_serving_unit)] = None
    sub : Optional[List["DigestEntry"]] = None
    
class Ingredient(ResponseBaseModel):
    text : Optional[str] = None
    quantity : Optional[float] = None
    measure : Annotated[Optional[MetricServingUnit], BeforeValidator(val_metric_serving_unit)] = None
    food_details : Annotated[Optional[Union[str, FoodDetails]], Field(alias="food")] = None
    weight : Optional[float] = None
    food_id : Annotated[Optional[str], Field(alias=("foodId"))] = None

class Recipe(ResponseBaseModel):
    uri : Optional[str] = None
    label : Optional[str] = None
    image : Optional[HttpUrl] = None
    images : Optional[Dict[ImageSizesEdamam, RecipeImages]] = None
    source : Optional[str] = None
    url : Optional[HttpUrl] = None
    shareAs : Optional[str] = None
    yield_ : Annotated[Optional[float], Field(alias=("yield"))] = None
    diet_labels : Annotated[Optional[List[DietLabel]], Field(alias=("dietLabels"))] = None
    health_labels : Annotated[Optional[List[Union[LabelsForAllergens,LabelsForIntolerances, LabelsForPreferencesOrDislikes, DietaryApproach]]], Field(alias=("healthLabels"))] = None
    cautions : Annotated[Optional[List[CautionLabel]], Field(alias=("cautions"))] = None
    ingredientLines : Optional[List[str]] = None
    ingredients : Optional[List[Ingredient]] = None
    calories : Optional[float] = None
    glycemic_index : Annotated[Optional[float], Field(alias=("glycemicIndex"))] = None
    inflammatory_index : Annotated[Optional[float], Field(alias=("inflammatoryIndex"))] = None
    total_co2_emissions : Annotated[Optional[float], Field(alias=("totalCo2Emissions"))] = None
    co2_emissions_class : Annotated[Optional[Co2EmissionsEdamam], Field(alias=("co2EmissionsClass"))] = None
    total_weight : Annotated[Optional[float], Field(alias=("totalWeight"))] = None
    cuisine_type : Annotated[Optional[List[CuisineType]], Field(alias=("cuisineType"))] = None
    meal_type : Annotated[Optional[List[MealTypeEdamam]], Field(alias=("mealType"))] = None
    dish_type : Annotated[Optional[List[DishType]], Field(alias=("dishType"))] = None
    instructions : Optional[List[str]] = None
    tags : Optional[List[str]] = None
    external_id : Annotated[Optional[str], Field(alias=("externalId"))] = None
    total_nutrients : Annotated[Optional[Dict[str, NutrientInfo]], Field(alias=("totalNutrients"))] = None
    total_daily : Annotated[Optional[Dict[str, NutrientInfo]], Field(alias=("totalDaily"))] = None
    digest : Annotated[Optional[List[DigestEntry]], Field(alias=("digest"))] = None
    
class LinkNextSection(ResponseBaseModel):
    title : Optional[str]
    href : HttpUrl
    
class LinkTop(ResponseBaseModel):
    next_ : Annotated[LinkNextSection, Field(alias=("next"))]

class LinkSelection(ResponseBaseModel):
    self_ : Annotated[LinkNextSection, Field(alias=("self"))]

class LinkGetRecipes(ResponseBaseModel):
    self_ : Annotated[Optional[LinkNextSection], Field(alias=("self"), default=None)]
    next_ : Annotated[Optional[LinkNextSection], Field(alias=("next"), default=None)]
    
class HitRecipes(ResponseBaseModel):
    recipe : Optional[Recipe] = None
    _links : Optional[LinkGetRecipes] = None

class RecipeLeaf(ResponseBaseModel):
    uri_or_recipe : Annotated[Union[HttpUrl, Recipe], Field(alias="assigned")]
    _links : Optional[LinkSelection] = None
class MealBranch(ResponseBaseModel):
    sections : Optional[Dict[MealTypeSectionEdamam, Union[RecipeLeaf, 'MealBranch']]] = None

MealBranch.model_rebuild()
class MealPlanResponse(ResponseBaseModel):
    status : Optional[ResponseStatusEdamam] = None
    _links : Optional[LinkTop] = None
    selection : Optional[List[MealBranch]] = None

class RecipesGetResponse(ResponseBaseModel):
    from_ : Annotated[Optional[NonNegativeInt], Field(alias=("from"), default=None)]
    to : Optional[PositiveInt] = None
    count : Optional[PositiveInt] = None
    _links : Optional[LinkGetRecipes] = None
    hits : Optional[List[HitRecipes]] = None
    
DigestEntry.model_rebuild()