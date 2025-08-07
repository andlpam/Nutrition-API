from pydantic import BaseModel, Field, ConfigDict, PositiveInt, NonNegativeInt,HttpUrl, PositiveFloat, NonNegativeFloat
from typing import List, Optional, Union, Any, Dict, Annotated
from enums import FoodTypeFatSecret, FoodImageFatSecret, RatingFatSecret, ValuesFatSecret, DefaultFatSecret

class FatSecretBaseModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
        strict=False
    )

# --- 1. Base and Common Models ---

class FatSecretBaseModel(BaseModel):
    """Base model with shared configuration."""
    model_config = ConfigDict(
        extra="forbid",        # Disallow extra fields in the input data.
        populate_by_name=True, # Allow using field names or aliases.
        strict=False           # Coerce types (e.g., "5" -> 5). Crucial for this API.
    )

class Serving(FatSecretBaseModel):
    """
    A robust, shared model for serving information.
    Most nutritional values are numeric.
    """
    # Identifiers
    serving_id: Optional[str] = None
    serving_description: Optional[str] = None
    serving_url: Optional[str] = None

    # Serving Size Details
    metric_serving_amount: Optional[PositiveFloat] = None
    metric_serving_unit: Optional[str] = None
    number_of_units: Optional[PositiveFloat] = None
    measurement_description: Optional[str] = None
    
    # Nutritional Information (as numbers for calculations)
    calories: Optional[NonNegativeFloat] = None
    carbohydrate: Optional[NonNegativeFloat] = None
    protein: Optional[NonNegativeFloat] = None
    fat: Optional[NonNegativeFloat] = None
    saturated_fat: Optional[NonNegativeFloat] = None
    polyunsaturated_fat: Optional[NonNegativeFloat] = None
    monounsaturated_fat: Optional[NonNegativeFloat] = None
    trans_fat: Optional[NonNegativeFloat] = Field(None, alias="trans_fat") # Alias for recipe serving
    cholesterol: Optional[NonNegativeFloat] = None
    sodium: Optional[NonNegativeFloat] = None
    potassium: Optional[NonNegativeFloat] = None
    fiber: Optional[NonNegativeFloat] = None
    sugar: Optional[NonNegativeFloat] = None
    added_sugars: Optional[NonNegativeFloat] = None

    # Vitamins & Minerals
    vitamin_d: Optional[NonNegativeFloat] = None
    vitamin_a: Optional[NonNegativeFloat] = None
    vitamin_c: Optional[NonNegativeFloat] = None
    calcium: Optional[NonNegativeFloat] = None
    iron: Optional[NonNegativeFloat] = None
    
    # Flags
    is_default: Optional[bool] = Field(None, alias="is_default") # foods.get.v4 returns 'true'/'false' as a string


class PaginationInfo(FatSecretBaseModel):
    """Shared model for paginated results."""
    max_results: PositiveInt = Field(le=50)
    total_results: NonNegativeInt
    page_number: NonNegativeInt


# --- 2. Endpoint: foods.search (v3) ---

class FoodSearchResultItem(FatSecretBaseModel):
    food_id: str
    food_name: str
    food_type: FoodTypeFatSecret
    brand_name: Optional[str] = None # Often present for 'Brand' type foods
    food_url: HttpUrl
    # In search results, 'servings' can be a single object or a list
    servings: Optional[Union[dict, dict[str, list[Serving]]]] = Field(None, alias="servings")

class FoodsContainer(FatSecretBaseModel):
    """The 'foods' object contains a list of 'food' items."""
    food: List[FoodSearchResultItem]

class FoodsSearchResponse(PaginationInfo):
    """Top-level response model for the foods.search endpoint."""
    foods: FoodsContainer


# --- 3. Endpoint: food.get (v4) ---

class FoodImage(FatSecretBaseModel):
    image_url: HttpUrl
    image_type: str # e.g., "pack", "product"

class FoodImagesContainer(FatSecretBaseModel):
    food_image: List[FoodImage]

class FoodSubCategory(FatSecretBaseModel):
    food_sub_category_name: str
    
class FoodSubCategoriesContainer(FatSecretBaseModel):
    food_sub_category: List[FoodSubCategory]

class Allergen(FatSecretBaseModel):
    id: str
    name: str
    value: bool # API returns "yes" or "no"

class AllergensContainer(FatSecretBaseModel):
    allergen: List[Allergen]

class Preference(FatSecretBaseModel):
    id: str
    name: str
    value: bool # API returns "yes" or "no"
    
class PreferencesContainer(FatSecretBaseModel):
    preference: List[Preference]
    
class ServingsContainerGet(FatSecretBaseModel):
    serving: List[Serving]

class FoodDetail(FatSecretBaseModel):
    food_id: str
    food_name: str
    food_type: FoodTypeFatSecret
    food_url: HttpUrl
    brand_name: Optional[str] = None
    servings: ServingsContainerGet
    food_images: Optional[FoodImagesContainer] = None
    food_sub_categories: Optional[FoodSubCategoriesContainer] = None
    allergens: Optional[AllergensContainer] = None
    preferences: Optional[PreferencesContainer] = None

class FoodGetResponse(FatSecretBaseModel):
    """Top-level response model for the food.get.v4 endpoint."""
    food: FoodDetail


# --- 4. Endpoint: recipe.get (v2) ---

class RecipeCategory(FatSecretBaseModel):
    recipe_category_name: str
    recipe_category_url: HttpUrl

class RecipeCategoriesContainer(FatSecretBaseModel):
    recipe_category: List[RecipeCategory]

class RecipeType(FatSecretBaseModel):
    recipe_type: str

class RecipeTypesContainer(FatSecretBaseModel):
    recipe_type: List[RecipeType]

class RecipeImage(FatSecretBaseModel):
    recipe_image: HttpUrl

class RecipeImagesContainer(FatSecretBaseModel):
    recipe_image: List[RecipeImage]

class Direction(FatSecretBaseModel):
    direction_number: PositiveInt
    direction_description: str

class DirectionsContainer(FatSecretBaseModel):
    direction: List[Direction]

class Ingredient(FatSecretBaseModel):
    food_id: str
    food_name: str
    serving_id: str
    number_of_units: PositiveFloat
    measurement_description: str
    ingredient_url: HttpUrl
    ingredient_description: str

class IngredientsContainer(FatSecretBaseModel):
    ingredient: List[Ingredient]
    
class ServingSizesContainer(FatSecretBaseModel):
    serving: Serving # Recipe 'serving_sizes' contains a single 'serving' object

class RecipeDetail(FatSecretBaseModel):
    recipe_id: str
    recipe_name: str
    recipe_url: HttpUrl
    recipe_description: str
    number_of_servings: PositiveInt
    preparation_time_min: Optional[NonNegativeInt] = None
    cooking_time_min: Optional[NonNegativeInt] = None
    rating: Optional[RatingFatSecret] = None
    
    # Nested container objects
    recipe_categories: Optional[RecipeCategoriesContainer] = None
    recipe_types: Optional[RecipeTypesContainer] = None
    recipe_images: Optional[RecipeImagesContainer] = None
    serving_sizes: ServingSizesContainer # This field contains nutritional info per serving
    ingredients: IngredientsContainer
    directions: DirectionsContainer
    
class RecipeGetResponse(FatSecretBaseModel):
    """Top-level response model for the recipe.get endpoint."""
    recipe: RecipeDetail


# --- 5. Endpoint: recipes.search (v3) ---

class RecipeNutrition(FatSecretBaseModel):
    calories: NonNegativeFloat
    carbohydrate: NonNegativeFloat
    protein: NonNegativeFloat
    fat: NonNegativeFloat

class RecipeSearchResultItem(FatSecretBaseModel):
    recipe_id: str
    recipe_name: str
    recipe_description: Optional[str] = None
    recipe_image: HttpUrl # In search, this is a direct URL string
    recipe_url: HttpUrl
    rating: Optional[RatingFatSecret] = None
    nutrition: RecipeNutrition
    # In search results, ingredients are often a single concatenated string
    ingredients: Optional[str] = None

class RecipesContainer(FatSecretBaseModel):
    """The 'recipes' object contains a list of 'recipe' items."""
    recipe: List[RecipeSearchResultItem]

class RecipesSearchResponse(PaginationInfo):
    """Top-level response model for the recipes.search endpoint."""
    recipes: RecipesContainer
    
    
