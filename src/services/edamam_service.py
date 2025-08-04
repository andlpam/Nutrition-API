from fastapi import HTTPException, status
import httpx
from schemas.edamam_request_schemas import MealPlanRequest
from core.config import get_settings
from pydantic import ValidationError

settings = get_settings()
class EdamamService :
    
    def __init__(self):
        self.api_key = settings.EDAMAM_API_KEY
        self.client = httpx.AsyncClient(base_url=settings.EDAMAM_API_URL, params={"api_key" : self.api_key, "type" : ["public", "edamam-generic"]})
        self.app_id = settings.EDAMAM_API_ID
        
    async def get_meal_planner(self, data : MealPlanRequest) :
        
        try :
            response = await self.client.post(url=f"api/meal-planner/v1/{self.app_id}/select")
            response.raise_for_status()
            return response
        except httpx.HTTPStatusError as e :
            if e.response.status_code ==
        
            