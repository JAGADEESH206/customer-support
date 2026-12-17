"""Authentication schemas."""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field


class Token(BaseModel):
    """Token response schema."""

    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Token data schema."""

    user_id: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None


class UserBase(BaseModel):
    """Base user schema."""

    email: EmailStr
    username: str
    full_name: Optional[str] = None


class UserCreate(UserBase):
    """User creation schema."""

    password: str = Field(..., min_length=8)


class UserResponse(UserBase):
    """User response schema."""

    id: int
    is_active: bool
    role: str
    created_at: datetime

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    """User login schema."""

    email: EmailStr
    password: str


class CustomerBase(BaseModel):
    """Base customer schema."""

    name: str
    email: EmailStr
    phone: Optional[str] = None
    company: Optional[str] = None


class CustomerCreate(CustomerBase):
    """Customer creation schema."""

    pass


class CustomerResponse(CustomerBase):
    """Customer response schema."""

    id: int
    user_id: Optional[int] = None
    avatar_url: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True