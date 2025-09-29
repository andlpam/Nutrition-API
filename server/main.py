from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Request
from .routes import nutrition_plan, enums
from .core import config

settings = config.get_settings()

app = FastAPI(title="Food API",
              description="API for managing food items, nutrition plans, and meal logging version 1.0.",
              version="1.0.0",
              root_path="/api/v1")

origins = [
    settings.LOCAL_HOST_CLIENT,
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(nutrition_plan.router, prefix='/nutrition-plan', tags=["Nutrition Plan"])
app.include_router(enums.router, prefix='/enums', tags=["Enums"])

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "API de nutricao para atletas"}
