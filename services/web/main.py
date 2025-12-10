from fastapi import FastAPI
from services.web.auth import auth_backend, fastapi_users
from services.web.schemas.user import UserRead, UserCreate

from common.logger import configure_logging


configure_logging(service_name="WEB")


app = FastAPI(
    title="Telegram Assistant API",
    description="Backend API для управления подписками и пользователями.",
    version="1.0.0"
)

app.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix="/auth/jwt",
    tags=["Authentication"],  # Группировка
)

app.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix="/auth",
    tags=["Authentication"],
)

@app.get("/")
async def root():
    return {"message": "System is ready", "docs": "/docs"}