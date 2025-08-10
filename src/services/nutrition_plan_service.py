from fastapi import APIRouter, HTTPException,status
import httpx
from typing import List
from pydantic import ValidationError
from core.config import get_settings


class NutritionPlanService:
    """
    Service to manage nutrition plans, both to interact with fast api, Edamam Api and FatSecret Api 
    """
    def __init__(self):
