
from fastapi import HTTPException, status
import httpx
from ..schemas.edamam_schemas.edamam_request_schemas import MealPlanRequest
from ..schemas.edamam_schemas.edamam_response_schemas import MealPlanResponse, RecipesGetResponse
from ..schemas.edamam_schemas.errors import ErrorResponse
from ..core.config import get_settings
from pydantic import ValidationError, HttpUrl
from typing import Optional, List
from ..schemas.enums import RecipeFieldsEdamam
import json
from .helpers import do_chunks_for_api

settings = get_settings()

class EdamamService:
    
    def __init__(self):
        self.app_key = settings.EDAMAM_API_KEY
        self.app_id = settings.EDAMAM_API_ID
        self.edamam_account_user = settings.EDAMAM_ACCOUNT_USER
        self.client = httpx.AsyncClient(
            base_url=settings.EDAMAM_API_URL, 
            params={
                "beta": True,
                "app_key": self.app_key,
                "type": ["public"],
            },
            headers={
                'accept': 'application/json',
                'Content-Type': 'application/json',
                'Edamam-Account-User': self.edamam_account_user
            }
        )
        
    async def get_meal_planner(self, data: MealPlanRequest) -> MealPlanResponse:
        """
        Get meal plan from Edamam API with comprehensive error handling
        """
        try:
            # Convert Pydantic model to JSON
            request_data_dict = data.model_dump(mode='json', by_alias=True)
            
            response = await self.client.post(
                url=f"api/meal-planner/v1/{self.app_id}/select",
                json=request_data_dict,
                auth=(self.app_id, self.app_key)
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
                    try:
                        # Tenta obter os detalhes do erro em formato JSON
                        error_detail = http_error.response.json()
                    except Exception:
                        # Se falhar (ex: a resposta não é JSON), usa o texto bruto da resposta
                        error_detail = http_error.response.text
                    
                    raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        detail=f"Edamam API Authorization Error: {error_detail}"
                    )
                    
                case 403:
                    # Forbidden - API access denied
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail="Access denied to Edamam API. Check your subscription plan and permissions."
                    )

                case 415:
                    # Unsupported Media Type
                    raise HTTPException(
                        status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
                        detail="Unsupported media type sent to Edamam API. Ensure the request format is correct."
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
    async def get_recipes_by_uri(self, uri_list : List[str], beta :Optional[bool] = True, field : Optional[List[RecipeFieldsEdamam]]= None, accept_language : Optional[str] = None) -> RecipesGetResponse:
        
        #The api only accepts up to 20 recipes uris, we need to put them in chunks
        uri_chunks = do_chunks_for_api(lst=uri_list)
        all_hits = []
    
        # Se não houver URIs, retorna uma resposta vazia
        if len(uri_chunks) == 0:
            return RecipesGetResponse(from_field=0, to=0, count=0, hits=[])

        try:
            # 2. Iterar sobre cada lote de URIs
            for chunk in uri_chunks:
                
                params = {
                    "app_id": self.app_id
                }
                params["uri"] = [str(u) for u in chunk]
                if field:
                    params["field"] = [f.value for f in field]
                
                if beta is not None:
                    params["beta"] = beta
                headers = {}
                if accept_language:
                    headers["Accept-Language"] = accept_language

                response = await self.client.get(
                    url="/api/recipes/v2/by-uri",
                    params=params,
                    headers=headers
                )
                response.raise_for_status()
                response_data = response.json()

                # 3. Juntar os resultados de cada chamada
                if "hits" in response_data:
                    all_hits.extend(response_data["hits"])

            # 4. Construir o objeto de resposta final FORA do loop
            # Usamos o `from`, `to` e `count` com base no total de 'hits' que recebemos
            final_response_data = {
                "from": 1,
                "to": len(all_hits),
                "count": len(all_hits),
                "_links": {}, # Adicione links se necessário, ou deixe vazio
                "hits": all_hits
            }

            try:
            # 5. Validar e retornar o objeto completo no final
                response_obj = RecipesGetResponse.model_validate(final_response_data)
                return response_obj
            except ValidationError as e:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail=f"Invalid response format from Edamam API: {e}"
                )

        # O tratamento de erros permanece o mesmo
        except httpx.HTTPStatusError as e:
            try:
                error = ErrorResponse.model_validate(e.response.json())
                if e.response.status_code == status.HTTP_400_BAD_REQUEST:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=f"Bad request to Edamam API: {error.model_dump_json()}"
                    )
                else:
                    raise HTTPException(
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail=f"Permissions denied, you do not have access to this resource: {error.model_dump_json()}"
                    )
            except ValidationError:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail=f"Edamam API returned invalid error response: {e.response.text}"
                )
        except httpx.RequestError as e:
            raise HTTPException(
                status_code=500, # Ou um código mais apropriado
                detail=f"Failed to connect to Edamam API: {str(e)}"
            )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Unexpected error while processing Edamam API request: {str(e)}"
            )

    async def close_client(self):
        """Close the HTTP client"""
        await self.client.aclose()
