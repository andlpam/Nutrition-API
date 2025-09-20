
from pydantic import BaseModel, Field, PositiveInt, ConfigDict, PositiveFloat, EmailStr
from typing import Optional, List, Annotated 
from datetime import datetime
from .enums import UserActivityEdamam, UserSex, UserActivity, UserEthnicity, UserObjective, TrainingTypes, CautionLabel, DietaryApproach, Allergens
from .nutrition_plan_schemas import NutritionPlanList
from .rules_schemas import DecimalNumber
class UserBase(BaseModel):
    """Base user schema with common fields"""
    full_name: str = Field(..., max_length=100)
    email: EmailStr = Field(..., max_length=100)
    age: Optional[int] = Field(None, ge=0, le=150)
    sex: Optional[str] = Field(None, max_length=10)
    ethnicity: Optional[str] = Field(None, max_length=50)
    height_cm: Optional[DecimalNumber] = Field(None, ge=0, le=260)
    weight_kg: Optional[DecimalNumber] = Field(None, ge=0, le=635.5)
    training_type: TrainingTypes
    objective : UserObjective = UserObjective.MAINTENANCE
    living_country: Optional[str] = Field(None, max_length=100)
    
    dietary_preferences: Optional[str] = Field(None, max_length=500)
    dietary_dislikes: Optional[str] = Field(None, max_length=500)
    allergies: Optional[List[Allergens]] = Field(None, max_length=500)
    intolerances: Optional[List[CautionLabel]] = Field(None, max_length=500)
    dietary_approach: Optional[DietaryApproach] = Field(None, max_length=100)

    is_active: bool = Field(True)

class UserParametersInput(BaseModel):
    """Schema for user parameter input during registration"""
    model_config = ConfigDict(populate_by_name=True)
    sex: UserSex
    age: PositiveInt
    ethnicity: UserEthnicity
    
    height_cm: Annotated[DecimalNumber, Field(lt=260, max_digits=4, decimal_places=1)]
    weight_kg: Annotated[DecimalNumber, Field(lt=635.50, max_digits=5, decimal_places=2)]
    training_type: TrainingTypes
    objective: UserObjective = UserObjective.WEIGHT_LOSS
    living_country: Annotated[str, Field(max_length=100, default=None, alias="livingCountry")] = None

    
    dietary_preferences: Optional[str] = Field(None, max_length=500)
    dietary_dislikes: Optional[str] = Field(None, max_length=500)
    allergies: Optional[List[Allergens]] = Field(None, max_length=500)
    intolerances: Optional[List[CautionLabel]] = Field(None, max_length=500)
    dietary_approach: Optional[str] = Field(None, max_length=100)

    activity: UserActivity = UserActivity.SEDENTARY
    body_fat_percentage: Annotated[Optional[DecimalNumber], Field(gt=0, lt=100, default=None, alias="bodyFatPercentage")] = None
    

class UserCreate(UserBase):
    """Schema for creating a new user"""
    password: str = Field(..., min_length=8, max_length=100)

class UserUpdate(BaseModel):
    """Schema for updating a user"""
    full_name: Optional[str] = Field(None, max_length=100)
    age: Optional[int] = Field(None, ge=0, le=150)
    sex: Optional[str] = Field(None, max_length=10)
    ethnicity: Optional[str] = Field(None, max_length=50)
    living_country: Optional[str] = Field(None, max_length=100)
    
    height_cm: Optional[DecimalNumber] = Field(None, ge=0, le=260)
    weight_kg: Optional[DecimalNumber] = Field(None, ge=0, le=635.5)
    
    training_type: Optional[TrainingTypes] = None
    activity : Optional[UserActivity] = UserActivity.SEDENTARY
    objective : Optional[UserObjective] = UserObjective.MAINTENANCE
    
    dietary_preferences: Optional[str] = Field(None, max_length=500)
    dietary_dislikes: Optional[str] = Field(None, max_length=500)
    allergies: Optional[List[Allergens]] = Field(None, max_length=500)
    intolerances: Optional[List[CautionLabel]] = Field(None, max_length=500)
    dietary_approach: Optional[DietaryApproach] = Field(None, max_length=100)


    is_active: Optional[bool] = None

class UserRead(UserBase):
    """Schema for reading a user (excludes password)"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

class UserWithNutritionPlans(UserRead):
    """Schema for user with nutrition plans"""
    nutri_plans: List[NutritionPlanList] = []

class UserList(BaseModel):
    """Schema for listing users"""
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    full_name: str
    email: EmailStr
    training_type: TrainingTypes
    is_active: bool
    created_at: datetime

class UserLogin(BaseModel):
    """Schema for user login"""
    email: EmailStr
    password: str

class UserPasswordChange(BaseModel):
    """Schema for changing user password"""
    current_password: str
    new_password: str = Field(..., min_length=8, max_length=100)
