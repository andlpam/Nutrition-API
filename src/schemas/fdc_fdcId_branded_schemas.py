from pydantic import BaseModel, Field, ConfigDict, BeforeValidator, NonNegativeFloat
from pydantic.alias_generators import to_snake
from typing import Annotated, Optional, Any,Literal

def to_string(v: Any) -> str :
    return str(v)

class BaseModelConfig(BaseModel):
    model_config = ConfigDict(
        extra="ignore",
        alias_generator=to_snake,
        strict=True,
        )

class NutrientValue(BaseModelConfig):
    value : NonNegativeFloat
#Nota : Construir depois um custom validator para nao validar os aliases um a um
#Nota : Isto esta um nojo, mudar depois
class LabelNutrients(BaseModel):
    fat_g : Annotated[NutrientValue, Field(alias="fat")]
    saturated_fat_g : Annotated[NutrientValue, Field(alias="saturatedFat")]
    trans_fat_g : Annotated[NutrientValue, Field(alias="transFat")]
    cholesterol_mg : Annotated[NutrientValue, Field(alias="cholesterol")]
    sodium_mg : Annotated[NutrientValue, Field(alias="sodium")]
    carbohydrates_g : Annotated[NutrientValue, Field(alias="carbohydrates")]
    fiber_g : Annotated[NutrientValue, Field(alias="fiber")]
    sugars_g : Annotated[NutrientValue, Field(alias="sugars")]
    protein_g : Annotated[NutrientValue, Field(alias="protein")]
    calcium_mg : Annotated[NutrientValue, Field(alias="calcium")]
    iron_mg : Annotated[NutrientValue, Field(alias="iron")]
    potassium_mg : Annotated[NutrientValue, Field(alias="postassium")]
    calories_kcal : Annotated[NutrientValue, Field(alias="calories")]
    

class BrandedFoodItem(BaseModelConfig):
    fdc_id : Annotated[str, BeforeValidator(to_string)]
    description : str
    gtin_upc : Optional[str] = None
    
    data_type : Literal["Branded"]
    
    brand_owner : Optional[str] = None
    data_source : Optional[str] = None
    
    serving_size_g : Optional[NonNegativeFloat] = None
    serving_size_unit : Optional[str] = None
    
    household_serving_full_text : Optional[str] = None
    branded_food_category : Optional[str] = None
    
    ingredients : Optional[str] = None
    
    label_nutrients : LabelNutrients
    
    available_date: Optional[str] = None
    modified_date: Optional[str] = None
    publication_date: Optional[str] = None
    
    