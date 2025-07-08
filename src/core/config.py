from pydantic  import ValidationError
from pydantic_settings import BaseSettings
from functools import lru_cache
from urllib.parse import quote_plus

class Settings(BaseSettings):
    POSTGRES_USER: str
    POSTGRES_PASSWORD :str
    POSTGRES_DB : str
    POSTGRES_SERVER : str
    DATABASE_URL : str = ""
    CONNECTION_DEFS : str
    
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 24 * 7 * 60 #1 week
    
    USDA_API_KEY: str
    OPEN_FOOD_FACTS_API_URL: str = "https://world.openfoodfacts.org/api/v2"
    
    class Config:
        env_file=".env"
        env_file_encoding="utf-8"
        
    def __init__(self, **values):
        super().__init__(**values)
        encoded_password = quote_plus(self.POSTGRES_PASSWORD)
        
        self.DATABASE_URL = f"postgresql+psycopg2://{self.POSTGRES_USER}:{encoded_password}@{self.POSTGRES_SERVER}/{self.POSTGRES_DB}{self.CONNECTION_DEFS}"

                      
@lru_cache()
def get_settings():
    try:
        return Settings()
    except ValidationError as e:
            print("Couldn't load all environment variables. Please check .env file")
            print(e.json())
            raise