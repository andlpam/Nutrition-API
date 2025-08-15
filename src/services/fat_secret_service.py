
from fastapi import HTTPException, status
import httpx
from pydantic import ValidationError
from core.config import get_settings
from typing import Optional
import json
from ..schemas.enums import RegionsFatSecret, LanguagesFatSecret, FormatFatSecret, BrandTypeFatSecret
from ..schemas.fat_secret_schemas.foods import FoodBrandsResponseWrapper, FoodsSearchResponseWrapper, FoodsGetResponseWrapper

settings = get_settings()

class FatSecretService:
    
    def __init__(self):
        self.app_key = settings.FAT_SECRET_CLIENT_KEY
        self.app_id = settings.FAT_SECRET_CLIENT_ID_KEY
        self.client = httpx.AsyncClient(
            base_url=settings.FAT_SECRET_API_URL,
            params={
                "app_id": self.app_id,
                "app_key": self.app_key,
            }
        )
    
    async def search_foods(
        self,
        search_expression:Optional[str] = None,
        page_number: Optional[int] = None,
        max_results: Optional[int] = 20,
        include_sub_categories: Optional[bool] = True,
        include_food_images: Optional[bool] = True,
        include_food_attributes: Optional[bool] = True,
        flag_default_serving : Optional[bool] = True,
        region : Optional[RegionsFatSecret] = None,
        language : Optional[LanguagesFatSecret] = None,
        format_choice : Optional[FormatFatSecret] = FormatFatSecret.JSON
        ) -> FoodsSearchResponseWrapper:
        """
        Search for foods in the FatSecret database
        """
        try:
            params = {
                "search_expression": search_expression,
                "page_number": page_number,
                "max_results": max_results,
                "include_sub_categories": include_sub_categories,
                "include_food_images": include_food_images,
                "include_food_attributes": include_food_attributes,
                "flag_default_serving": flag_default_serving,
                "region": region,
                "language": language,
                "format": format_choice
            }
            
            response = await self.client.get("/foods/search/v3", params=params)
            response.raise_for_status()
            
            response_data = response.json()
            
            try:
                foods_response = FoodsSearchResponseWrapper.model_validate(response_data)
                return foods_response
                
            except ValidationError as validation_error:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail=f"Invalid response format from FatSecret API: {validation_error}"
                )
                
        except httpx.HTTPStatusError as http_error:
            status_code = http_error.response.status_code
            
            match status_code:
                case 400:
                    try:
                        error_detail = http_error.response.json()
                    except:
                        error_detail = http_error.response.text
                    
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=f"Invalid search parameters for FatSecret API: {error_detail}"
                    )
                
                case 401:
                    raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        detail="Invalid FatSecret API credentials. Check your app_id and app_key."
                    )
                
                case 403:
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail="Access denied to FatSecret API. Check your subscription plan."
                    )
                
                case 429:
                    raise HTTPException(
                        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                        detail="FatSecret API rate limit exceeded. Please try again later."
                    )
                
                case 500:
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail="FatSecret API is experiencing internal issues."
                    )
                
                case 503:
                    raise HTTPException(
                        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                        detail="FatSecret API is temporarily unavailable."
                    )
                
                case _:
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail=f"FatSecret API error {status_code}: {http_error.response.text}"
                    )
                    
        except httpx.RequestError as request_error:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Failed to connect to FatSecret API: {str(request_error)}"
            )
            
        except json.JSONDecodeError:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="FatSecret API returned invalid JSON response"
            )
            
        except Exception as general_error:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Unexpected error while processing FatSecret API request: {str(general_error)}"
            )
    
    async def get_food(
        self,
        food_id:int,
        format_choice: Optional[FormatFatSecret] = FormatFatSecret.JSON,
        include_sub_categories: Optional[bool] = True,
        include_food_images: Optional[bool] = True,
        include_food_attributes: Optional[bool] = True,
        flag_default_serving: Optional[bool] = True,
        region : Optional[RegionsFatSecret] = None,
        language : Optional[LanguagesFatSecret] = None
    ) -> FoodsGetResponseWrapper:
        """
        Get detailed information about a specific food
        """
        try:
            params = {
                "food_id": food_id,
                "format": format_choice,
                "include_sub_categories": include_sub_categories,
                "include_food_images": include_food_images,
                "include_food_attributes": include_food_attributes,
                "flag_default_serving": flag_default_serving,
                "region": region,
                "language": language
            }
            
            response = await self.client.get("/rest/food/v4", params=params)
            response.raise_for_status()
            
            response_data = response.json()
            
            try:
                food_response = FoodsGetResponseWrapper.model_validate(response_data)
                return food_response
                
            except ValidationError as validation_error:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail=f"Invalid food response from FatSecret API: {validation_error}"
                )
                
        except httpx.HTTPStatusError as http_error:
            status_code = http_error.response.status_code
            
            match status_code:
                case 400:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Invalid food_id parameter for FatSecret API"
                    )
                
                case 404:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail=f"Food with ID {food_id} not found in FatSecret database"
                    )
                
                case _:
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail=f"FatSecret API error {status_code}: {http_error.response.text}"
                    )
                    
        except httpx.RequestError as request_error:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Failed to connect to FatSecret API: {str(request_error)}"
            )
            
    async def get_all_food_brands(
        self,
        starts_with : str = None,
        brand_type : Optional[BrandTypeFatSecret] = None,
        region : Optional[RegionsFatSecret] = None,
        language : Optional[LanguagesFatSecret] = None,
        format_choice : Optional[FormatFatSecret] = FormatFatSecret.JSON
    ) -> FoodBrandsResponseWrapper:
        params = {
            "starts_with": starts_with,
            "brand_type": brand_type,
            "region": region,
            "language": language,
            "format": format_choice
        }
        try :
            response = await self.client.get("/rest/brands/v2", params=params)
            
            response.raise_for_status()
            
            response_data = response.json()
            
            try:
                brands_response = FoodBrandsResponseWrapper.model_validate(response_data)
                return brands_response
            except ValidationError as validation_error:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail=f"Invalid brands response from FatSecret API: {validation_error}"
                )
        except httpx.HTTPStatusError as http_error:
            status_code = http_error.response.status_code

            match status_code:
                case 400:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Invalid parameters for FatSecret API"
                    )

                case 404:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="Food brands not found in FatSecret database"
                    )

                case _:
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail=f"FatSecret API error {status_code}: {http_error.response.text}"
                    )

        except httpx.RequestError as request_error:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Failed to connect to FatSecret API: {str(request_error)}"
            )

    async def close_client(self):
        """Close the HTTP client"""
        await self.client.aclose()
