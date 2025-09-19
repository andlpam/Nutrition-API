from .base import BaseFood, FoodAttributes, FoodImages, Serving, PaginatedResponse, BaseModelConfig, FoodSubCategories, Servings
from typing import List, Optional

class FoodDetails(BaseFood):
    food_sub_categories : Optional[FoodSubCategories] = None
    food_images : Optional[FoodImages] = None
    food_attributes : Optional[FoodAttributes] = None
    servings : Optional[Servings] = None

class FoodGetDetails(FoodDetails):
    brand_name: str

class Results(BaseModelConfig):
    food: List[FoodDetails] = []

class FoodBrandsResponse(BaseModelConfig):
    food_brand : List[str] = []

class FoodBrandsResponseWrapper(BaseModelConfig):
    food_brands: FoodBrandsResponse

class FoodsSearchResponse(PaginatedResponse):
    results : Results

class FoodsSearchResponseWrapper(BaseModelConfig):
    foods_search: FoodsSearchResponse

class FoodsGetResponseWrapper(BaseModelConfig):
    food: FoodGetDetails