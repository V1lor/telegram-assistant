from typing import Optional
from fastapi_users import schemas
from pydantic import ConfigDict, Field

class UserRead(schemas.BaseUser[int]):
    telegram_id: Optional[int] = Field(
        default=None,
        description="ID пользователя в Telegram",
        examples=[123456789]
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "id": 1,
                "email": "user@example.com",
                "is_active": True,
                "is_superuser": False,
                "is_verified": False,
                "telegram_id": 123456789
            }
        }
    )

class UserCreate(schemas.BaseUserCreate):
    telegram_id: Optional[int] = Field(
        default=None,
        description="Можно сразу указать Telegram ID (необязательно)"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "email": "new_user@example.com",
                "password": "strongpassword123",
                "is_active": True,
                "is_superuser": False,
                "is_verified": False
            }
        }
    )

class UserUpdate(schemas.BaseUserUpdate):
    telegram_id: Optional[int] = Field(None, description="Обновить привязку к Telegram")