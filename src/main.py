from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi import Request
from .routes import nutrition_plan
from .core import config

settings = config.get_settings()

app = FastAPI(title="Food API",
              description="API for managing food items, nutrition plans, and meal logging.",
              version="1.0.0")

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "API de nutricao para atletas"}

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("user_form.html", {"request": request})

app.include_router(nutrition_plan.router)