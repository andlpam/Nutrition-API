
from fastapi import HTTPException, status
import httpx
from pydantic import ValidationError
from server.core.config import get_settings
from typing import Optional
import json
from ..schemas.enums import RegionsFatSecret, LanguagesFatSecret, FormatFatSecret, BrandTypeFatSecret
from ..schemas.fat_secret_schemas.foods import FoodBrandsResponseWrapper, FoodsSearchResponseWrapper, FoodsGetResponseWrapper
from ..schemas.fat_secret_schemas.base import JsonWebToken
import time

settings = get_settings()

class FatSecretService:
    
    def __init__(self):
        self.client = httpx.AsyncClient(
            base_url=settings.FAT_SECRET_API_URL,
            
        )
        self.token = None
        self.token_expires_at = 0
    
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
        format_choice : Optional[FormatFatSecret] = FormatFatSecret.JSON.value
        ) -> FoodsSearchResponseWrapper:
        """
        Search for foods in the FatSecret database
        """
        await self.get_valid_token()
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
            headers = {
                "Authorization": f"Bearer {self.token}"
            }
            response = await self.client.get("/foods/search/v3", params=params, headers=headers)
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
            # Check if the response content is XML
            if '<?xml' in response.text:
                # Here you could parse the XML to get the specific error code and message
                # For now, a generic message is sufficient to indicate the problem.
                raise HTTPException(
                    status_code=status.HTTP_502_BAD_GATEWAY,
                    detail=f"FatSecret API returned an XML error response: {response.text}"
                )
            else:
                # The response is neither JSON nor a recognized XML error
                raise HTTPException(
                    status_code=status.HTTP_502_BAD_GATEWAY,
                    detail="FatSecret API returned an invalid JSON response"
                )
            
        except Exception as general_error:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Unexpected error while processing FatSecret API request: {str(general_error)}"
            )

    async def get_valid_token(self, grant_type: str = "client_credentials", scope: str = "premier") -> JsonWebToken:
        if self.token and self.token_expires_at > time.time():
            return self.token
        try:
            data = {
                "grant_type": grant_type,
                "scope": scope
            }
            auth = httpx.BasicAuth(settings.FAT_SECRET_CLIENT_ID, settings.FAT_SECRET_CLIENT_KEY)
            response = await self.client.post(url=settings.FAT_SECRET_AUTH_URL, data=data, auth=auth)

            response.raise_for_status()
            response_data = response.json()
            self.token = response_data["access_token"]
            self.token_expires_at = time.time() + response_data.get("expires_in")
            print(f"Token received for search: {self.token}, and expires at {round(self.token_expires_at,)}")
            return JsonWebToken.model_validate(response_data)
        
        except httpx.HTTPError as http_error:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail=f"FatSecret API error: {http_error}"
            )

    async def close_client(self):
        """Close the HTTP client"""
        await self.client.aclose()
  
