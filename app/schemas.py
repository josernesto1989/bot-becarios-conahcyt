from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class AspiranteCreate(BaseModel):
    email: EmailStr
    passport_id: str


class AspiranteResponse(BaseModel):
    id: int
    email: str
    passport_id: str
    notificado: bool
    creado_en: datetime

    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    message: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None


class UserLogin(BaseModel):
    username: str
    password: str


class UserCreate(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    activo: bool
    creado_en: datetime

    class Config:
        from_attributes = True