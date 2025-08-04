from pydantic import BaseModel, Field, ConfigDict, HttpUrl
from typing import Annotated, List
from enums import MealType


class ValidateMeals()

class ReceiveBaseModel(BaseModel) :
    model_config = ConfigDict(
        strict=True,
        populate_by_name=True,
        extra="ignore")

class Link(ReceiveBaseModel):
    title : str = ""
    href : HttpUrl
    
class Links(ReceiveBaseModel):
    self_link : Annotated[Link, Field(alias="self")]
    
class RecipeAssigned(ReceiveBaseModel):
    assigned : HttpUrl
    links : Annotated[Links, Field(alias="_links")]

class Selection(ReceiveBaseModel):
    sections : List

class MealSections(ReceiveBaseModel):
    status    
