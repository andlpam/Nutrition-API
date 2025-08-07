import httpx
from pydantic import ValidationError
from core.config import get_settings


settings = get_settings()
class FatSecretService:
    
    def __init__(self):
        self.app_key = settings.FAT_SECRET_CLIENT_KEY
        self.app_id = settings.FAT_SECRET_CLIENT_ID_KEY
        self.client = httpx.AsyncClient(
            base_url=settings.FAT_SECRET_API_URL
            params= {
                "app_id" : self.app_id,
                "app_key" : self.app_key,
            })