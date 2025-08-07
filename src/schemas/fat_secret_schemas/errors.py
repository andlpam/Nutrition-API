# In schemas/errors.py
from pydantic import BaseModel
from .base import BaseModelConfig

class ErrorWrapper(BaseModelConfig):
    code: int
    message: str

class FatSecretError(BaseModelConfig):
    error: ErrorWrapper