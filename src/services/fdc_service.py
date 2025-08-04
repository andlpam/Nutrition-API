from fastapi import HTTPException,status
import httpx 
from schemas.fdc_fdcId_branded_schemas import BrandedFoodItem
from schemas.fdc_search_schemas import SearchResult, FoodDataType
from typing import List,Type,TypeVar,T
from pydantic import ValidationError, BaseModel
from core.config import get_settings

T = TypeVar("T", bound=BaseModel)
settings = get_settings()
class FdcService:
    """
    Interacts with the Food Central Data API of USDA
    """
    def __init__(self):
        self.api_key = settings.USDA_API_KEY
        self.client = httpx.AsyncClient(
            base_url=settings.FOOD_CENTRAL_DATA_API_URL,
            params={"api_key": self.api_key}
        )
    
    def __repr__(self):
        print(f"api_key : {self.api_key}, base_url :{self.base_url}")
        
    async def aux_get_request(self, url : str,params:dict, response_model: Type[T]) -> T:
        
        try:
            response = await self.client.get(url=url, params=params)
            response.raise_for_status()
            return response_model.model_validate(response.json())
        
        except httpx.HTTPStatusError as e:
            if e.response.status_code == status.HTTP_404_NOT_FOUND:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Food not found"
                )
            else:
                raise HTTPException(
                    status_code=e.response.status_code,
                    detail=f"Error fetching data from the API, bad input parameter: {e.response.status_code}"
                )
        except httpx.RequestError as e:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Service unavailable. Please try again later"
            )
        except ValidationError as e:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"Validation error: {e.json()}"
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"An internal error occurred: {str(e)}"
            )
        
    
    async def search_foods(self, query:str, dataType:List[FoodDataType]) -> SearchResult:
        params = {"query": query, "dataType" : dataType}
        return await self.aux_get_request(
            url="/v1/foods/search",
            params=params,
            response_model=SearchResult
        )
         
    async def get_food(self, fdcId:str):
        return await self.aux_get_request(
            url = f"/v1/food/{fdcId}",
            params = {}, #api_key is in the client params 
            response_model= BrandedFoodItem
        )
    
    async def close_client(self):
        """closes the httpx client"""
        await self.client.aclose()
        