
from fastapi import HTTPException, status
import httpx
from schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest
from schemas.edamam_schemas.edamam_response_schemas import MealPlanResponse, ValidateMeals
from core.config import get_settings
from pydantic import ValidationError
from typing import Optional
import json

settings = get_settings()

class EdamamService:
    
    def __init__(self):
        self.api_key = settings.EDAMAM_API_KEY
        self.app_id = settings.EDAMAM_API_ID
        self.client = httpx.AsyncClient(
            base_url=settings.EDAMAM_API_URL, 
            params={
                "app_id": self.app_id,
                "app_key": self.api_key,
                "type": ["public", "edamam-generic"]
            }
        )
        
    async def get_meal_planner(self, data: MealPlanRequest) -> MealPlanResponse:
        """
        Get meal plan from Edamam API with comprehensive error handling
        """
        try:
            # Convert Pydantic model to JSON
            request_data = data.model_dump_json(by_alias=True)
            
            response = await self.client.post(
                url=f"api/meal-planner/v1/{self.app_id}/select",
                json=request_data,
                headers={"Content-Type": "application/json"}
            )
            
            # Handle HTTP status errors
            response.raise_for_status()
            
            # Parse response JSON
            response_data = response.json()
            
            # Validate response with Pydantic schema
            try:
                meal_plan_response = MealPlanResponse.model_validate(response_data)
                return meal_plan_response
                
            except ValidationError as validation_error:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail=f"Invalid response format from Edamam API: {validation_error}"
                )
                
        except httpx.HTTPStatusError as http_error:
            status_code = http_error.response.status_code
            
            match status_code:
                case 400:
                    # Bad Request - Invalid parameters or request format
                    try:
                        error_detail = http_error.response.json()
                    except:
                        error_detail = http_error.response.text
                        
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=f"Invalid request parameters sent to Edamam API: {error_detail}"
                    )
                    
                case 401:
                    # Unauthorized - Invalid API credentials
                    raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        detail="Invalid Edamam API credentials. Please check your API key and app ID."
                    )
                    
                case 403:
                    # Forbidden - API access denied
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail="Access denied to Edamam API. Check your subscription plan and permissions."
                    )
                
                case 429:
                    # Too Many Requests - Rate limit exceeded
                    raise HTTPException(
                        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                        detail="Edamam API rate limit exceeded. Please try again later."
                    )
                    
                case 500:
                    # Internal Server Error
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail="Edamam API is experiencing internal issues. Please try again later."
                    )
                    
                case 503:
                    # Service Unavailable
                    raise HTTPException(
                        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                        detail="Edamam API is temporarily unavailable. Please try again later."
                    )
                    
                case _:
                    # Other HTTP errors
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail=f"Edamam API returned error {status_code}: {http_error.response.text}"
                    )
                    
        except httpx.RequestError as request_error:
            # Network errors, timeouts, connection issues
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Failed to connect to Edamam API: {str(request_error)}"
            )
            
        except json.JSONDecodeError:
            # Invalid JSON response
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="Edamam API returned invalid JSON response"
            )
            
        except Exception as general_error:
            # Catch-all for unexpected errors
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Unexpected error while processing Edamam API request: {str(general_error)}"
            )
    
    async def validate_meals(self, data: MealPlanRequest) -> ValidateMeals:
        """
        Validate meal plan with Edamam API
        """
        try:
            request_data = data.model_dump(by_alias=True)
            
            response = await self.client.post(
                url=f"api/meal-planner/v1/{self.app_id}/validation",
                json=request_data,
                headers={"Content-Type": "application/json"}
            )
            
            response.raise_for_status()
            response_data = response.json()
            
            try:
                validate_response = ValidateMeals.model_validate(response_data)
                return validate_response
                
            except ValidationError as validation_error:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail=f"Invalid validation response from Edamam API: {validation_error}"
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
                        detail=f"Invalid meal plan validation parameters: {error_detail}"
                    )
                
                case 401:
                    raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        detail="Invalid Edamam API credentials for validation endpoint."
                    )
                
                case 403:
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail="Access denied to Edamam validation API."
                    )
                
                case 429:
                    raise HTTPException(
                        status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                        detail="Edamam validation API rate limit exceeded."
                    )
                case 500:
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail="Edamam validation API is experiencing internal issues."
                    )

                case 503:
                    raise HTTPException(
                        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                        detail="Edamam API is temporarily unavailable. Please try again later."
                    )
                
                case _:
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail=f"Edamam validation API error {status_code}: {http_error.response.text}"
                    )
                
        except httpx.RequestError as request_error:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Failed to connect to Edamam validation API: {str(request_error)}"
            )
            
        except json.JSONDecodeError:
            raise HTTPException(
                status_code=status.HTTP_502_BAD_GATEWAY,
                detail="Edamam validation API returned invalid JSON response"
            )
            
        except Exception as general_error:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Unexpected error during meal plan validation: {str(general_error)}"
            )
    
    async def close_client(self):
        """Close the HTTP client"""
        await self.client.aclose()
