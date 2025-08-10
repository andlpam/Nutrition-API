from fastapi import FastAPI
from .core import config

settings = config.get_settings()

app = FastAPI(title="Food API",
              description="API for managing food items, nutrition plans, and meal logging.",
              version="1.0.0")

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "API de nutricao para atletas"}


