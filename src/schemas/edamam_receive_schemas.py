from pydantic import BaseModel, Field, ConfigDict, HttpUrl
from typing import Annotated, List, Optional, Dict
from src.schemas.enums import MealType, ResponseStatusEdamam


class ReceiveBaseModel(BaseModel):
    model_config = ConfigDict(strict=True,
                              populate_by_name=True,
                              extra="forbid")


class Link(ReceiveBaseModel):
    title: str = ""
    href: HttpUrl


class Links(ReceiveBaseModel):
    self_link: Annotated[Link, Field(alias="self")]


class NutrientInfo(ReceiveBaseModel):
    label: str
    quantity: float
    unit: str


class Ingredient(ReceiveBaseModel):
    text: str
    quantity: Optional[float] = None
    measure: Optional[str] = None
    food: Optional[str] = None
    weight: Optional[float] = None
    food_category: Optional[str] = Field(None, alias="foodCategory")
    food_id: Optional[str] = Field(None, alias="foodId")
    image: Optional[HttpUrl] = None


class Digest(ReceiveBaseModel):
    label: str
    tag: str
    schema_value: Annotated[str, Field(alias="schemaOrgTag")]
    total: float
    has_rdl: Annotated[bool, Field(alias="hasRDI")]
    daily: float
    unit: str
    sub: Optional[List["Digest"]] = None


class Images(ReceiveBaseModel):
    thumbnail: Optional[HttpUrl] = Field(None, alias="THUMBNAIL")
    small: Optional[HttpUrl] = Field(None, alias="SMALL")
    regular: Optional[HttpUrl] = Field(None, alias="REGULAR")
    large: Optional[HttpUrl] = Field(None, alias="LARGE")


class Recipe(ReceiveBaseModel):
    uri: str
    label: str
    image: Optional[HttpUrl] = None
    images: Optional[Images] = None
    source: str
    url: HttpUrl
    share_as: Annotated[str, Field(alias="shareAs")]
    yield_value: Annotated[int, Field(alias="yield")]
    diet_labels: Annotated[List[str], Field(alias="dietLabels")]
    health_labels: Annotated[List[str], Field(alias="healthLabels")]
    cautions: List[str]
    ingredient_lines: Annotated[List[str], Field(alias="ingredientLines")]
    ingredients: List[Ingredient]
    calories: float
    total_co2_emissions: Annotated[Optional[float],
                                   Field(None, alias="totalCO2Emissions")]
    co2_emissions_class: Annotated[Optional[str],
                                   Field(None, alias="co2EmissionsClass")]
    total_weight: Annotated[float, Field(alias="totalWeight")]
    total_time: Annotated[Optional[float], Field(None, alias="totalTime")]
    cuisine_type: Annotated[List[str], Field(alias="cuisineType")]
    meal_type: Annotated[List[MealType], Field(alias="mealType")]
    dish_type: Annotated[List[str], Field(alias="dishType")]
    total_nutrients: Annotated[Dict[str, NutrientInfo],
                               Field(alias="totalNutrients")]
    total_daily: Annotated[Dict[str, NutrientInfo], Field(alias="totalDaily")]
    digest: List[Digest]


class RecipeAssigned(ReceiveBaseModel):
    assigned: HttpUrl
    links: Annotated[Links, Field(alias="_links")]


class Selection(ReceiveBaseModel):
    sections: List["MealSection"]


class MealSection(ReceiveBaseModel):
    status: ResponseStatusEdamam
    assigned: Optional[List[RecipeAssigned]] = None
    sections: Optional[List["MealSection"]] = None


class ValidateMeals(ReceiveBaseModel):
    status: ResponseStatusEdamam
    warnings: Optional[List[str]] = None
    selection: List[Selection]


class MealPlanResponse(ReceiveBaseModel):
    status: ResponseStatusEdamam
    selection: List[Selection]


# Rebuild models to resolve forward references
Digest.model_rebuild()
MealSection.model_rebuild()
