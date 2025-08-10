from fastapi import FastAPI
from .core import config

settings = config.get_settings()

app = FastAPI(title="Food API",
              description="API for managing food items, nutrition plans, and meal logging.",
              version="1.0.0")

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "API de nutricao para atletas"}


from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timedelta
from typing import Dict, Any

app = FastAPI(title="Nutrition Plan API", version="1.0.0")

# Configure CORS for Flutter frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Nutrition Plan API is running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

# Mock endpoint for meal plan generation
@app.post("/api/nutrition-plan/generate")
async def generate_mock_meal_plan(request: Dict[str, Any]) -> Dict[str, Any]:
    """
    Mock endpoint that returns a sample 7-day meal plan
    This is for frontend testing purposes
    """
    
    # Sample mock data
    mock_meal_plan = {
        "user_profile": {
            "user_id": 1,
            "training_type": "strength",
            "objective": "muscle_gain",
            "tdee": 2200,
            "recommended_meals_per_day": 4,
            "macro_distribution": {
                "protein_percentage": 30,
                "carbs_percentage": 45,
                "fat_percentage": 25
            }
        },
        "nutrition_constraints": {
            "size": 7,
            "meals_per_day": 4,
            "daily_calories": {"min": 2000, "max": 2400},
            "protein_grams": {"min": 150, "max": 180},
            "hydration_ml": 3500
        },
        "meal_plan": {
            "plan_id": f"mock_plan_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "created_date": datetime.now().isoformat(),
            "plan_duration": "7 days",
            "daily_meals": []
        },
        "hydration_plan": {
            "daily_water_ml": 3500,
            "pre_workout_ml": 500,
            "post_workout_ml": 750,
            "electrolyte_drinks": 2
        },
        "meal_timing_guide": {
            "breakfast": "07:00-08:00",
            "lunch": "12:00-13:00", 
            "snack": "15:30-16:00",
            "dinner": "19:00-20:00"
        }
    }
    
    # Generate 7 days of mock meals
    sample_meals = [
        {"name": "Oatmeal with Berries", "type": "breakfast", "calories": 350},
        {"name": "Chicken Salad", "type": "lunch", "calories": 450},
        {"name": "Protein Smoothie", "type": "snack", "calories": 200},
        {"name": "Salmon with Quinoa", "type": "dinner", "calories": 600},
        {"name": "Greek Yogurt Bowl", "type": "breakfast", "calories": 320},
        {"name": "Turkey Wrap", "type": "lunch", "calories": 400},
        {"name": "Mixed Nuts", "type": "snack", "calories": 180},
        {"name": "Beef Stir Fry", "type": "dinner", "calories": 550}
    ]
    
    for day in range(1, 8):
        day_plan = {
            "day": day,
            "date": (datetime.now() + timedelta(days=day-1)).strftime('%Y-%m-%d'),
            "meals": [
                {
                    "meal_type": "breakfast",
                    "recipe_title": sample_meals[(day-1) % len(sample_meals)]["name"],
                    "calories": sample_meals[(day-1) % len(sample_meals)]["calories"],
                    "image_url": "https://via.placeholder.com/300x200?text=Meal+Image"
                },
                {
                    "meal_type": "lunch", 
                    "recipe_title": sample_meals[(day+1) % len(sample_meals)]["name"],
                    "calories": sample_meals[(day+1) % len(sample_meals)]["calories"],
                    "image_url": "https://via.placeholder.com/300x200?text=Meal+Image"
                },
                {
                    "meal_type": "snack",
                    "recipe_title": sample_meals[(day+2) % len(sample_meals)]["name"],
                    "calories": sample_meals[(day+2) % len(sample_meals)]["calories"],
                    "image_url": "https://via.placeholder.com/300x200?text=Meal+Image"
                },
                {
                    "meal_type": "dinner",
                    "recipe_title": sample_meals[(day+3) % len(sample_meals)]["name"],
                    "calories": sample_meals[(day+3) % len(sample_meals)]["calories"],
                    "image_url": "https://via.placeholder.com/300x200?text=Meal+Image"
                }
            ],
            "daily_totals": {
                "calories": 1500 + (day * 50),  # Varying daily calories
                "protein": 120 + (day * 5),
                "carbs": 180 + (day * 8),
                "fat": 60 + (day * 3)
            }
        }
        mock_meal_plan["meal_plan"]["daily_meals"].append(day_plan)
    
    return mock_meal_plan

# Mock user authentication endpoint
@app.post("/api/auth/login")
async def mock_login(credentials: Dict[str, str]):
    """Mock login endpoint for frontend testing"""
    email = credentials.get("email")
    password = credentials.get("password")
    
    if not email or not password:
        raise HTTPException(status_code=400, detail="Email and password required")
    
    # Mock successful login for any credentials
    return {
        "access_token": "mock_jwt_token_12345",
        "token_type": "bearer",
        "user": {
            "id": 1,
            "email": email,
            "full_name": "Mock User",
            "training_type": "strength",
            "objective": "muscle_gain"
        }
    }

@app.post("/api/auth/register") 
async def mock_register(user_data: Dict[str, Any]):
    """Mock registration endpoint for frontend testing"""
    required_fields = ["email", "password", "full_name"]
    
    for field in required_fields:
        if field not in user_data:
            raise HTTPException(status_code=400, detail=f"{field} is required")
    
    # Mock successful registration
    return {
        "message": "User registered successfully",
        "user": {
            "id": 2,
            "email": user_data["email"],
            "full_name": user_data["full_name"],
            "training_type": user_data.get("training_type", "general"),
            "created_at": datetime.now().isoformat()
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)
