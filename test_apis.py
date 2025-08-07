
#!/usr/bin/env python3
"""
Test script for Edamam and FatSecret APIs
"""
import asyncio
import json
from src.services.edamam_service import EdamamService
from .src.services.fat_secret_service import FatSecretService
from .src.schemas.edamam_request_schemas import MealPlanRequest, Plan, Accept, Fit, Exclude
from src.core.config import get_settings

async def test_edamam_api():
    """Test Edamam API endpoints"""
    print("🧪 Testing Edamam API...")
    
    edamam_service = EdamamService()
    
    try:
        # Test meal plan request
        meal_plan_data = MealPlanRequest(
            plan=Plan(
                accept=Accept(
                    all=[
                        {"health": ["vegetarian"]},
                        {"diet": ["balanced"]}
                    ]
                ),
                fit=Fit(
                    ENERC_KCAL={"min": 1800, "max": 2200}
                ),
                exclude=Exclude(
                    all=[
                        {"health": ["tree-nut-free"]},
                        {"dish": ["drinks"]}
                    ]
                )
            ),
            size=7,
            plan_type="week"
        )
        
        print("📋 Testing meal planner...")
        meal_plan_response = await edamam_service.get_meal_planner(meal_plan_data)
        print(f"✅ Meal plan response status: {meal_plan_response.status}")
        print(f"📊 Number of selections: {len(meal_plan_response.selection)}")
        
        # Test meal validation
        print("🔍 Testing meal validation...")
        validate_response = await edamam_service.validate_meals(meal_plan_data)
        print(f"✅ Validation response status: {validate_response.status}")
        if validate_response.warnings:
            print(f"⚠️  Warnings: {len(validate_response.warnings)}")
        
    except Exception as e:
        print(f"❌ Edamam API test failed: {str(e)}")
    
    finally:
        await edamam_service.close_client()

async def test_fat_secret_api():
    """Test FatSecret API endpoints"""
    print("\n🧪 Testing FatSecret API...")
    
    fat_secret_service = FatSecretService()
    
    try:
        # Test food search
        print("🔍 Testing food search...")
        foods_response = await fat_secret_service.search_foods(
            search_expression="chicken breast",
            max_results=5
        )
        print(f"✅ Found {foods_response.total_results} foods")
        print(f"📄 Page {foods_response.page_number}, showing {foods_response.max_results} results")
        
        # Test recipe search
        print("🍳 Testing recipe search...")
        recipes_response = await fat_secret_service.search_recipes(
            search_expression="pasta",
            max_results=3
        )
        print(f"✅ Found recipes")
        
        # If we have food results, test getting a specific food
        if hasattr(foods_response.results, 'food') and foods_response.results.food:
            first_food = foods_response.results.food[0]
            if hasattr(first_food, 'food_id'):
                print(f"📋 Testing get food details for ID: {first_food.food_id}")
                food_detail = await fat_secret_service.get_food(str(first_food.food_id))
                print(f"✅ Got detailed food information")
        
    except Exception as e:
        print(f"❌ FatSecret API test failed: {str(e)}")
    
    finally:
        await fat_secret_service.close_client()

async def test_api_configurations():
    """Test API configurations and credentials"""
    print("\n🔧 Testing API Configurations...")
    
    settings = get_settings()
    
    # Check Edamam config
    print("📡 Edamam Configuration:")
    print(f"   API URL: {settings.EDAMAM_API_URL}")
    print(f"   API ID: {'✅ Set' if settings.EDAMAM_API_ID else '❌ Missing'}")
    print(f"   API Key: {'✅ Set' if settings.EDAMAM_API_KEY else '❌ Missing'}")
    
    # Check FatSecret config
    print("📡 FatSecret Configuration:")
    print(f"   API URL: {settings.FAT_SECRET_API_URL}")
    print(f"   Client ID: {'✅ Set' if settings.FAT_SECRET_CLIENT_ID_KEY else '❌ Missing'}")
    print(f"   Client Key: {'✅ Set' if settings.FAT_SECRET_CLIENT_KEY else '❌ Missing'}")

async def main():
    """Main test function"""
    print("🚀 Starting API Tests...\n")
    
    await test_api_configurations()
    await test_edamam_api()
    await test_fat_secret_api()
    
    print("\n✨ API Tests Complete!")

if __name__ == "__main__":
    asyncio.run(main())
