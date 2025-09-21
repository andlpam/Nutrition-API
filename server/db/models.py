#Models, Session Local,Base
from datetime import datetime
from typing import List, Optional, Union
#Usar Column apenas para tabelas de juncao sem atributos adicionais
from sqlalchemy import Column, Integer, ForeignKey, DateTime, String, Float, Boolean, func, Enum as SQLEnum, Text, Numeric
from sqlalchemy.orm import relationship, mapped_column, Mapped, declarative_base
from ..schemas.enums import TrainingTypes, SourceTypes, UserObjective, Allergens, DietaryApproach, CautionLabel, UserSex, MealTypeSectionEdamam as MealType
from ..db.database import Base

class Food(Base):

    __tablename__ = "FoodItem"

    # Primary identification
    id : Mapped[int] = mapped_column(primary_key=True)

    # External API identifiers
    edamam_food_id : Mapped[Optional[str]] = mapped_column(String(100))
    fat_secret_food_id : Mapped[Optional[str]] = mapped_column(String(50))

    # Basic food information
    name : Mapped[str] = mapped_column(String(200))
    brand_name : Mapped[Optional[str]] = mapped_column(String(200))
    food_type : Mapped[Optional[str]] = mapped_column(String(200))  # Generic/Brand from FatSecret
    food_category : Mapped[Optional[str]] = mapped_column(String(200))

    # Edamam specific fields
    edamam_uri : Mapped[Optional[str]] = mapped_column(String(200))
    edamam_measure_label : Mapped[Optional[str]] = mapped_column(String(100))
    edamam_measure_weight : Mapped[Optional[float]] = mapped_column(Float(precision=2))

    # Nutritional information per 100g (standardized)
    calories_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    protein_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    carbs_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    fat_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    fiber_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    sugar_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))

    # Fat breakdown
    saturated_fat_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    monounsaturated_fat_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    polyunsaturated_fat_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    trans_fat_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))

    # Minerals (mg per 100g)
    sodium_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    potassium_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    calcium_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    iron_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    magnesium_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    phosphorus_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    zinc_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))

    # Vitamins
    vitamin_a_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mcg RAE
    vitamin_c_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mg
    vitamin_d_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mcg
    vitamin_e_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mg
    vitamin_k_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mcg
    vitamin_b6_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mg
    vitamin_b12_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mcg
    folate_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mcg
    niacin_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mg
    riboflavin_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mg
    thiamin_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mg

    # Additional nutritional data
    cholesterol_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mg
    caffeine_per_100g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # mg

    # Serving information
    serving_size_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    serving_description : Mapped[Optional[str]] = mapped_column(String(200))

    # Food properties
    is_cooked : Mapped[Optional[bool]] = mapped_column(Boolean(), default = False)
    is_liquid : Mapped[Optional[bool]] = mapped_column(Boolean(), default = False)

    # Edamam labels (stored as JSON strings or separate fields)
    diet_labels : Mapped[Optional[str]] = mapped_column(Text)  # JSON string of diet labels
    health_labels : Mapped[Optional[str]] = mapped_column(Text)  # JSON string of health labels
    cautions : Mapped[Optional[str]] = mapped_column(Text)  # JSON string of caution labels

    # Image URLs
    image_url : Mapped[Optional[str]] = mapped_column(String(200))
    thumbnail_url : Mapped[Optional[str]] = mapped_column(String(200))

    # Source tracking
    source : Mapped[str] = mapped_column(SQLEnum(SourceTypes, name="source_type_enum", create_type=True), nullable=False, default=SourceTypes.GENERIC)

    # API response data (for debugging/reference)
    raw_api_data : Mapped[Optional[str]] = mapped_column(Text)  # Store original API response as JSON

    # Relationships
    recipe_ingredients : Mapped[List["RecipeIngredient"]] = relationship(back_populates="food")
    meal_plans : Mapped[List["MealPlan"]] = relationship(back_populates="food")
    # Timestamps
    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())

    def __repr__(self) -> str:
        return f"""Food(id={self.id}, name='{self.name}', brand_name='{self.brand_name}', 
                calories_per_100g={self.calories_per_100g}, protein_per_100g={self.protein_per_100g}, 
                carbs_per_100g={self.carbs_per_100g}, fat_per_100g={self.fat_per_100g}, 
                source='{self.source}', created_at={self.created_at})"""

class Recipe(Base):

    __tablename__ = "Recipe"

    # Primary identification
    id : Mapped[int] = mapped_column(primary_key=True)

    # External API identifiers
    edamam_uri : Mapped[Optional[str]] = mapped_column(String(200))
    fat_secret_recipe_id : Mapped[Optional[str]] = mapped_column(String(200))

    # Basic recipe information
    name : Mapped[str] = mapped_column(String(200))
    description : Mapped[Optional[str]] = mapped_column(Text)

    # Recipe details
   
    url : Mapped[Optional[str]] = mapped_column(String(200))  # Original recipe URL
    yield_servings : Mapped[Optional[int]] = mapped_column(Integer())
    total_time_minutes : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    prep_time_minutes : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    cook_time_minutes : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))

    # Classification
    cuisine_types : Mapped[Optional[str]] = mapped_column(Text)  # JSON string
    meal_types : Mapped[Optional[str]] = mapped_column(Text)  # JSON string  
    dish_types : Mapped[Optional[str]] = mapped_column(Text)  # JSON string
    diet_labels : Mapped[Optional[str]] = mapped_column(Text)  # JSON string
    health_labels : Mapped[Optional[str]] = mapped_column(Text)  # JSON string
    cautions : Mapped[Optional[str]] = mapped_column(Text)  # JSON string

    # Nutritional information (total recipe)
    total_calories : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    total_weight_g : Mapped[Optional[float]] = mapped_column(Float(precision=2))

    # Per serving nutritional information
    calories_per_serving : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    protein_per_serving : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    carbs_per_serving : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    fat_per_serving : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    fiber_per_serving : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    sugar_per_serving : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    sodium_per_serving : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))

    # Instructions and ingredients
    ingredient_lines : Mapped[Optional[str]] = mapped_column(Text)  # JSON string of ingredient lines
    instructions : Mapped[Optional[str]] = mapped_column(Text)

    # Images
    image_url : Mapped[Optional[str]] = mapped_column(String(200))
    thumbnail_url : Mapped[Optional[str]] = mapped_column(String(200))

    # Source tracking
    source : Mapped[str] = mapped_column(SQLEnum(SourceTypes, name="source_type_enum"), nullable=False, default=SourceTypes.GENERIC)

    # API response data
    raw_api_data : Mapped[Optional[str]] = mapped_column(Text)

    # Relationships
    ingredients : Mapped[List["RecipeIngredient"]] = relationship(back_populates="recipe")
    meal_plans : Mapped[List["MealPlan"]] = relationship(back_populates="recipe")
    # Timestamps
    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())

    def __repr__(self) -> str:
        return f"""Recipe(id={self.id}, name='{self.name}', yield_servings={self.yield_servings}, 
                calories_per_serving={self.calories_per_serving}, source='{self.source}')"""

class RecipeIngredient(Base):

    __tablename__ = "RecipeIngredient"

    id : Mapped[int] = mapped_column(primary_key=True)
    recipe_id : Mapped[int] = mapped_column(ForeignKey("Recipe.id", ondelete="CASCADE"))
    food_id : Mapped[int] = mapped_column(ForeignKey("FoodItem.id", ondelete="CASCADE"))

    # Quantity information for this ingredient in the recipe
    quantity_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    quantity_unit : Mapped[Optional[str]] = mapped_column(String(200))  # "cups", "tbsp", "pieces", etc.
    quantity_amount : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))  # Amount in the specified unit

    # Optional ingredient description (e.g., "diced", "chopped", "to taste")
    preparation_note : Mapped[Optional[str]] = mapped_column(String(200))

    # Relationships
    recipe : Mapped["Recipe"] = relationship(back_populates="ingredients")
    food : Mapped["Food"] = relationship(back_populates="recipe_ingredients")

    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())

    def __repr__(self) -> str:
        return f"""RecipeIngredient(id={self.id}, recipe_id={self.recipe_id}, food_id={self.food_id}, 
                quantity_g={self.quantity_g}, quantity_unit='{self.quantity_unit}')"""

class MealPlan(Base):

    __tablename__ = "MealPlan"

    id : Mapped[int] = mapped_column(primary_key=True)
    daily_plan_id : Mapped[Optional[int]] = mapped_column(ForeignKey(column="DailyPlan.id", ondelete="CASCADE"))
    recipe_id : Mapped[Optional[int]] = mapped_column(ForeignKey(column="Recipe.id", ondelete="SET NULL"))
    food_id : Mapped[Optional[int]] = mapped_column(ForeignKey(column="FoodItem.id", ondelete="SET NULL"))
    
    meal_type : Mapped[MealType] = mapped_column(SQLEnum(MealType, name="meal_type_enum", create_type=True))
    meal_date : Mapped[datetime] = mapped_column(DateTime, nullable=False)
    # Quantity information
    quantity_consumed_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    quantity_consumed_unit : Mapped[Optional[str]] = mapped_column(String(50))  # Changed from Integer to String for unit names
    serving_multiplier : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2), default=1.0)

    # Logged nutritional values (calculated from quantity)
    logged_calories : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    logged_protein_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    logged_carbs_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    logged_fat_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    logged_fiber_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    logged_sugar_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    logged_sodium_mg : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))

    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())

    # Relationships
    daily_plan : Mapped[Optional["DailyPlan"]] = relationship(back_populates="meals")
    food : Mapped[Optional["Food"]] = relationship(back_populates="meal_plans")
    recipe : Mapped[Optional["Recipe"]] = relationship(back_populates="meal_plans")


    def __repr__(self):
        return f"""MealPlan(id={self.id}, daily_plan_id={self.daily_plan_id}, 
                recipe_id={self.recipe_id}, food_id={self.food_id}, 
                logged_calories={self.logged_calories})"""
                

class DailyPlan(Base):

    __tablename__ = "DailyPlan"

    id : Mapped[int] = mapped_column(primary_key=True)
    nutrition_plan_id : Mapped[Optional[int]] = mapped_column(ForeignKey(column="NutritionPlan.id", ondelete="CASCADE"))

    plan_date : Mapped[datetime] = mapped_column(DateTime, server_default=func.date_trunc('day', func.now()))
    notes : Mapped[Optional[str]] = mapped_column(String(1000))

    meals : Mapped[List["MealPlan"]] = relationship(back_populates="daily_plan")
    nutri_plan : Mapped[Optional["NutritionPlan"]] = relationship(back_populates="daily_plans")

    def __repr__(self):
        return f"""DailyPlan(id={self.id}, nutrition_plan_id={self.nutrition_plan_id}, plan_date={self.plan_date})"""

class NutritionPlan(Base):

    __tablename__ = "NutritionPlan"

    id : Mapped[int] = mapped_column(primary_key=True)
    user_id : Mapped[int] = mapped_column(ForeignKey("User.id", ondelete="CASCADE"))
    start_using_date : Mapped[datetime] = mapped_column(DateTime, server_default=func.date_trunc('minute', func.now()))
    end_using_date : Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    training_type : Mapped[str] = mapped_column(SQLEnum(TrainingTypes, name="training_type_enum", create_type=True), nullable=False)

    target_calories : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    target_protein_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    target_carbs_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    target_fat_g : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))

    is_active : Mapped[bool] = mapped_column(Boolean(), default=True)

    daily_plans : Mapped[List["DailyPlan"]] = relationship(back_populates="nutri_plan")
    user : Mapped[Optional["User"]] = relationship(back_populates="nutri_plans")

    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())

    def __repr__(self):
        return f"""NutritionPlan(id={self.id}, user_id={self.user_id}, training_type={self.training_type}, 
                target_calories={self.target_calories}, is_active={self.is_active})"""

class User(Base):

    __tablename__ = "User"

    id : Mapped[int] = mapped_column(primary_key=True)

    full_name : Mapped[str] = mapped_column(String(100), nullable=False)
    email : Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    age : Mapped[Optional[int]] = mapped_column(Integer())
    sex : Mapped[Optional[UserSex]] = mapped_column(SQLEnum(UserSex, name="user_sex_enum"), nullable=True)
    ethnicity : Mapped[Optional[str]] = mapped_column(String(50))
    living_country : Mapped[Optional[str]] = mapped_column(String(100), nullable=True)

    height_cm : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    weight_kg : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2))
    body_fat_percentage : Mapped[Optional[float]] = mapped_column(Numeric(precision=10, scale=2), nullable=True)

    training_type : Mapped[str] = mapped_column(SQLEnum(TrainingTypes, name="training_type_enum"), nullable=False)
    objective : Mapped[str] = mapped_column(SQLEnum(UserObjective, name="objective_enum"), nullable=False, default=UserObjective.MAINTENANCE)

    dietary_preferences : Mapped[Optional[str]] = mapped_column(Text)
    dietary_dislikes : Mapped[Optional[str]] = mapped_column(Text)
    allergies : Mapped[Optional[Allergens]] = mapped_column(SQLEnum(Allergens, name="allergens_enum"), nullable=True)
    intolerances : Mapped[Optional[CautionLabel]] = mapped_column(SQLEnum(CautionLabel, name="caution_label_enum"), nullable=True)
    dietary_approach : Mapped[Optional[DietaryApproach]] = mapped_column(SQLEnum(DietaryApproach, name="dietary_approach_enum"), nullable=True)

    nutri_plans : Mapped[List["NutritionPlan"]] = relationship(back_populates="user")

    is_active : Mapped[bool] = mapped_column(Boolean(), default=True)
    hashed_password : Mapped[str] = mapped_column(String(100), nullable=False)
    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())

    def __repr__(self):
        return f"""User(id={self.id}, full_name='{self.full_name}', email='{self.email}', 
                training_type={self.training_type}, is_active={self.is_active})"""