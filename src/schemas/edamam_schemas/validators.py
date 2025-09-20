from pydantic import BeforeValidator, AfterValidator
from typing import Any, Annotated, List, Optional, Union
from ..enums import MetricServingUnit

def val_health_labels(value : List[str]) -> List[str]:
    
       return [label.replace("_", "-") if "_" in label else label for label in value]


def val_metric_serving_unit(value : Union[str, None]) -> Union[MetricServingUnit, None]:  
       match value:
              case None: return None
              case "gram": return MetricServingUnit.GRAMS
              case "milliliter": return MetricServingUnit.MILLILITERS
              case "ounce": return MetricServingUnit.OZ
              case "liter": return MetricServingUnit.LITERS
              case _: return MetricServingUnit(value)