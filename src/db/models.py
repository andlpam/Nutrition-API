#Models, Session Local,Base
from datetime import datetime
from typing import List, Optional
#Usar Column apenas para tabelas de juncao sem atributos adicionais
from sqlalchemy import Column, Integer, ForeignKey, DateTime, String, Float, Boolean, func, Enum as SQLEnum
from sqlalchemy.orm import relationship, mapped_column, Mapped
from enum import Enum as PyEnum
from .database import Base

class MealTypes(PyEnum):
    LUNCH = "lunch"
    DINNER = "dinner"
    BREAKFAST = "breakfast"
    SNACK = "snack"
    MID_MORNING_SNACK = "mid_morning_snack"
    MID_AFTERNOON_SNACK = "mid_afternoon_snack"
    MID_NIGHT_SNACK = "mid_night_snack"

class TrainingTypes(PyEnum):
    STRENGTH = "strength"
    CARDIO = "cardio"
    FLEXIBILITY = "flexibility"
    MOBILITY = "mobility"
    ENDURANCE = "endurance"

class SourceTypes(PyEnum):
    FOOD_DATA_CENTRAL = "food_data_central"
    OPEN_FOOD_FACTS = "open_food_facts"
    GENERIC = "generic"
    USER_ADDED = "user_added"

class Food(Base):
    
    __tablename__ = "FoodItem"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    fdc_id : Mapped[Optional[str]] = mapped_column(String(30))
    open_food_facts_id : Mapped[Optional[str]] = mapped_column(String(30))
    
    name : Mapped[str] = mapped_column(String(200))
    brand_name : Mapped[Optional[str]] = mapped_column(String(200))
    
    calories_per_100g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    protein_per_100g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    carbs_per_100g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    fat_per_100g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    serving_size_g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    
    is_cooked : Mapped[Optional[bool]] = mapped_column(Boolean(), default = False)
    
    source : Mapped[str] = mapped_column(SQLEnum(SourceTypes, name="source_type_enum", create_type=True), nullable=False, default=SourceTypes.GENERIC)
    
    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())
    
    def __repr__(self) -> str:
        return f"""id= {self.id}, fdc_id={self.fdc_id}, open_food_facts_id={self.open_food_facts_id}, name={self.name}, 
                brand_name={self.brand_name}, calories_per_100g={self.calories_per_100g}, protein_per_100g={self.protein_per_100g}, 
                carbs_per_100g={self.carbs_per_100g}, fat_per_100g={self.fat_per_100g}, serving_size_g={self.serving_size_g}, source={self.source}, 
                created_at={self.created_at}, updated_at={self.updated_at}"""

class Meal(Base):
    
    __tablename__ = "Meal"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    
    meal_type : Mapped[str] = mapped_column(SQLEnum(MealTypes, name="meal_type_enum", create_type=True))
    meal_date : Mapped[datetime] = mapped_column(DateTime, nullable=False)
    
    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())
    
    def __repr__(self):
        return f"""id={self.id}, meal_type={self.meal_type}, meal_date={self.meal_date},
                created_at={self.created_at}, updated_at={self.updated_at}"""

class MealPlan(Base):
    
    __tablename__ = "MealPlan"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    meal_id : Mapped[int] = mapped_column(ForeignKey("Meal.id", ondelete="CASCADE"))
    food_id : Mapped[int] = mapped_column(ForeignKey("FoodItem.id", ondelete="CASCADE"))
    daily_plan_id : Mapped[Optional[int]] = mapped_column(ForeignKey(column="DailyPlan.id", ondelete="CASCADE"))
    
    quantity_consumed_g : Mapped[Optional[float]] = mapped_column(Float(2))
    quantity_consumed_unit : Mapped[Optional[int]] = mapped_column(Integer())
    
    logged_calories : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    logged_protein_g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    logged_carbs_g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    logged_fat_g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    
    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())
    
    daily_plan : Mapped[Optional["DailyPlan"]] = relationship(back_populates="meals")
    meal: Mapped["Meal"] = relationship()
    food: Mapped["Food"] = relationship()
    
    def __repr__(self):
        return f"""id={self.id}, meal_id={self.meal_id}, food_id={self.food_id}, daily_plan_id={self.daily_plan_id},
                quantity_consumed_g={self.quantity_consumed_g}, quantity_consumed_unit={self.quantity_consumed_unit},
                logged_calories={self.logged_calories}, logged_protein_g={self.logged_protein_g},
                logged_carbs_g={self.logged_carbs_g}, logged_fat_g={self.logged_fat_g},
                created_at={self.created_at}, updated_at={self.updated_at}"""
    
class DailyPlan(Base):
    
    __tablename__ = "DailyPlan"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    nutrition_plan_id : Mapped[Optional[int]] = mapped_column(ForeignKey(column="NutritionPlan.id", ondelete="CASCADE"))
    
    plan_date : Mapped[datetime] = mapped_column(DateTime, server_default=func.date_trunc('minute', func.now()))
    notes : Mapped[Optional[str]] = mapped_column(String(1000))
    
    meals : Mapped[List["MealPlan"]] = relationship(back_populates="daily_plan")
    nutri_plan : Mapped[Optional["NutritionPlan"]] = relationship(back_populates="daily_plans")
    
    def __repr__(self):
        return f"""id={self.id}, nutrition_plan_id={self.nutrition_plan_id}, plan_date={self.plan_date}, notes={self.notes}"""

class NutritionPlan(Base):
    
    __tablename__ = "NutritionPlan"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    user_id : Mapped[int] = mapped_column(ForeignKey("User.id", ondelete="CASCADE"))
    start_using_date : Mapped[datetime] = mapped_column(DateTime, server_default=func.date_trunc('minute', func.now()))
    end_using_date : Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    training_type : Mapped[str] = mapped_column(SQLEnum(TrainingTypes, name="training_type_enum", create_type=True), nullable=False)
    
    target_calories : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    target_protein_g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    target_carbs_g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    target_fat_g : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    
    is_active : Mapped[bool] = mapped_column(Boolean(), default=True)
    
    daily_plans : Mapped[List["DailyPlan"]] = relationship(back_populates="nutri_plan")
    user : Mapped[Optional["User"]] = relationship(back_populates="nutri_plans")
    
    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())
    
    def __repr__(self):
        return f"""id={self.id}, user_id={self.user_id}, start_using_date={self.start_using_date}, end_using_date={self.end_using_date},
                training_type={self.training_type}, target_calories={self.target_calories}, target_protein_g={self.target_protein_g},
                target_carbs_g={self.target_carbs_g}, target_fat_g={self.target_fat_g}, is_active={self.is_active},
                created_at={self.created_at}, updated_at={self.updated_at}"""

class User(Base):
    
    __tablename__ = "User"
    
    id : Mapped[int] = mapped_column(primary_key=True)
    
    full_name : Mapped[str] = mapped_column(String(100), nullable=False)
    email : Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    age : Mapped[Optional[int]] = mapped_column(Integer())
    sex : Mapped[Optional[str]] = mapped_column(String(10))
    ethnicity : Mapped[Optional[str]] = mapped_column(String(50))
    
    height_cm : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    weight_kg : Mapped[Optional[float]] = mapped_column(Float(precision=2))
    training_type : Mapped[str] = mapped_column(SQLEnum(TrainingTypes, name="training_type_enum"), nullable=False)
    dietary_preferences : Mapped[Optional[str]] = mapped_column(String(500))
    dietary_dislikes : Mapped[Optional[str]] = mapped_column(String(500))
    allergies : Mapped[Optional[str]] = mapped_column(String(500))
    intolerances : Mapped[Optional[str]] = mapped_column(String(500))
    dietary_approach : Mapped[Optional[str]] = mapped_column(String(100))
    
    nutri_plans : Mapped[List["NutritionPlan"]] = relationship(back_populates="user")
    
    is_active : Mapped[bool] = mapped_column(Boolean(), default=True)
    hashed_password : Mapped[str] = mapped_column(String(100), nullable=False)
    created_at : Mapped[datetime] = mapped_column(server_default=func.now())
    updated_at : Mapped[Optional[datetime]] = mapped_column(onupdate=func.now())
    
    def __repr__(self):
        return f"""id={self.id}, full_name={self.full_name}, email={self.email}, age={self.age}, sex={self.sex},
                ethnicity={self.ethnicity}, height_cm={self.height_cm}, weight_kg={self.weight_kg},
                training_type={self.training_type}, dietary_preferences={self.dietary_preferences},
                dietary_dislikes={self.dietary_dislikes}, allergies={self.allergies}, intolerances={self.intolerances},
                dietary_approach={self.dietary_approach}, is_active={self.is_active}, hashed_password={self.hashed_password},
                created_at={self.created_at}, updated_at={self.updated_at}"""
