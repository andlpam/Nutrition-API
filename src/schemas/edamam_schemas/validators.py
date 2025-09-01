from pydantic import BeforeValidator, AfterValidator
from typing import Any, Annotated, List

def val_health_labels(value : List[str]) -> List[str]:
    
       return [label.replace("_", "-") if "_" in label else label for label in value] 
