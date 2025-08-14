
from fastapi import HTTPException, status
import httpx
from pydantic import ValidationError
from core.config import get_settings
from schemas.fat_secret_schemas.food_get import FoodsSearchResponse, FoodGetResponse
from schemas.fat_secret_schemas.recipes import RecipesSearchResponse, RecipeGetResponse
from typing import Optional
import json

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
    
    async def search_foods(self, search_expression: str, page_number: int = 0, max_results: int = 50) -> FoodsSearchResponse:
        """
        Search for foods in the FatSecret database
        """
        try:
            params = {
                "method": "foods.search",
                "search_expression": search_expression,
                "page_number": page_number,
                "max_results": max_results,
                "format": "json"
            }
            
            response = await self.client.get("/foods/search", params=params)
            response.raise_for_status()
            
            response_data = response.json()
            
            try:
                foods_response = FoodsSearchResponse.model_validate(response_data)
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
    
    async def get_food(self, food_id: str) -> FoodGetResponse:
        """
        Get detailed information about a specific food
        """
        try:
            params = {
                "method": "food.get",
                "food_id": food_id,
                "format": "json"
            }
            
            response = await self.client.get("/rest/server.api", params=params)
            response.raise_for_status()
            
            response_data = response.json()
            
            try:
                food_response = FoodGetResponse.model_validate(response_data)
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
    
    async def search_recipes(self, search_expression: str, page_number: int = 0, max_results: int = 50) -> RecipesSearchResponse:
        """
        Search for recipes in the FatSecret database
        """
        try:
            params = {
                "method": "recipes.search",
                "search_expression": search_expression,
                "page_number": page_number,
                "max_results": max_results,
                "format": "json"
            }
            
            response = await self.client.get("/rest/server.api", params=params)
            response.raise_for_status()
            
            response_data = response.json()
            
            try:
                recipes_response = RecipesSearchResponse.model_validate(response_data)
                return recipes_response
                
            except ValidationError as validation_error:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail=f"Invalid recipes response from FatSecret API: {validation_error}"
                )
                
        except httpx.HTTPStatusError as http_error:
            status_code = http_error.response.status_code
            
            match status_code:
                case 400:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Invalid search parameters for FatSecret recipes API"
                    )
                
                case 404:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail="No recipes found matching the search criteria"
                    )
                
                case _:
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail=f"FatSecret recipes API error {status_code}: {http_error.response.text}"
                    )
                    
        except httpx.RequestError as request_error:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Failed to connect to FatSecret recipes API: {str(request_error)}"
            )
    
    async def get_recipe(self, recipe_id: str) -> RecipeGetResponse:
        """
        Get detailed information about a specific recipe
        """
        try:
            params = {
                "method": "recipe.get",
                "recipe_id": recipe_id,
                "format": "json"
            }
            
            response = await self.client.get("/rest/server.api", params=params)
            response.raise_for_status()
            
            response_data = response.json()
            
            try:
                recipe_response = RecipeGetResponse.model_validate(response_data)
                return recipe_response
                
            except ValidationError as validation_error:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail=f"Invalid recipe response from FatSecret API: {validation_error}"
                )
                
        except httpx.HTTPStatusError as http_error:
            status_code = http_error.response.status_code
            
            match status_code:
                case 400:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Invalid recipe_id parameter for FatSecret API"
                    )
                
                case 404:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail=f"Recipe with ID {recipe_id} not found in FatSecret database"
                    )
                
                case _:
                    raise HTTPException(
                        status_code=status.HTTP_502_BAD_GATEWAY,
                        detail=f"FatSecret recipe API error {status_code}: {http_error.response.text}"
                    )
                    
        except httpx.RequestError as request_error:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Failed to connect to FatSecret recipe API: {str(request_error)}"
            )
    
    async def close_client(self):
        """Close the HTTP client"""
        await self.client.aclose()
