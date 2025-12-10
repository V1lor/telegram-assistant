from fastapi import FastAPI
from common.config import settings

app = FastAPI(title="Telegram Assistant API")

@app.get("/")
async def root():
    return {"message": "Hello from Web Service", "db_url": settings.DATABASE_URL}