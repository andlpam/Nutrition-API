# In schemas/errors.py
from pydantic import BaseModel

class ErrorWrapper(BaseModel):
    code: int
    message: str

class FatSecretError(BaseModel):
    error: ErrorWrapper