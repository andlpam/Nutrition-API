from fastapi import APIRouter, HTTPException,status
import httpx
from typing import List
from pydantic import ValidationError
from core.config import get_settings


