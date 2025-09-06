from pydantic import BaseModel, ConfigDict, Field, RootModel
from typing import Annotated, Optional, List
from ..enums import httpResponsesEdamam
class ErrorBaseModel(BaseModel):
    model_config = ConfigDict(strict=False,
                              populate_by_name=True,
                              extra="ignore")


class ErrorCode(ErrorBaseModel):
    error_code : Annotated[Optional[httpResponsesEdamam], Field(description="The HTTP response code", default=None, alias="errorCode")]  
    message : Optional[str] = None
    params : Optional[List[str]] = None

class ErrorResponse(RootModel[List[ErrorCode]]):
    pass
    