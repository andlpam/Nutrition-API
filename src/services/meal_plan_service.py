from fastapi import APIRouter, HTTPException,status
import httpx
from schemas.fdc_fdcId_branded_schemas import BrandedFoodItem
from schemas.fdc_search_schemas import SearchResult
from typing import List
from pydantic import ValidationError
from core.config import get_settings


