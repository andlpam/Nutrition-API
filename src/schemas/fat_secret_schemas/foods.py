from typing import List, Optional
from pydantic import BaseModel, model_validator, Any
from .base import BaseFood, PaginatedResponse, BaseModelConfig
# from.base import BaseFood # Assuming base models are in base.py

class FoodSummary(BaseModelConfig):
    food_type: str
    brand_name: Optional[str]
    food_url: str

class FoodListWrapper(BaseModelConfig):
    food: List

class FoodsSearchResponse(PaginatedResponse):
    results: FoodListWrapper

    # This model validator unnests the data from the API response
    @model_validator(mode='before')
    @classmethod
    def unnest_foods_search(cls, data: Any) -> Any:
        if isinstance(data, dict) and 'foods_search' in data:
            search_data = data['foods_search']
            if 'results' in search_data and 'food' in search_data['results']:
                # Restructure the data to match the Pydantic model
                restructured_data = {
                    'page_number': search_data.get('page_number'),
                    'max_results': search_data.get('max_results'),
                    'total_results': search_data.get('total_results'),
                    'results': {
                        'food': search_data['results']['food']
                    }
                }
                return restructured_data
        return data
    
class ServingListWrapper(BaseModelConfig):
    serving: List

class FoodDetailed(FoodSummary):
    servings: ServingListWrapper

class FoodGetResponse(BaseModelConfig):
    food: FoodDetailed