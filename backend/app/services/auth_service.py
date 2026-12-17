"""Authentication service."""

from typing import Optional, Tuple
from datetime import timedelta
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.models.user import User
from app.schemas.auth import UserCreate, UserResponse
from app.utils.security import (
    verify_password,
    get_password_hash,
    create_access_token,
)
from app.config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


class AuthService:
    """Service for authentication operations."""

    async def authenticate_user(
        self,
        email: str,
        password: str,
        db: AsyncSession,
    ) -> Optional[User]:
        """Authenticate a user by email and password."""
        result = await db.execute(
            select(User).where(User.email == email, User.is_active == True)
        )
        user = result.scalar_one_or_none()

        if not user:
            return None

        if not verify_password(password, user.hashed_password):
            return None

        return user

    async def create_user(
        self,
        user_in: UserCreate,
        db: AsyncSession,
    ) -> User:
        """Create a new user."""
        hashed_password = get_password_hash(user_in.password)
        user = User(
            email=user_in.email,
            username=user_in.username,
            full_name=user_in.full_name,
            hashed_password=hashed_password,
        )
        db.add(user)
        await db.commit()
        await db.refresh(user)
        return user

    def create_access_token_for_user(self, user_id: int, email: str, role: str) -> str:
        """Create an access token for a user."""
        data = {
            "sub": str(user_id),
            "email": email,
            "role": role,
        }
        access_token_expires = timedelta(
            minutes=settings.access_token_expire_minutes
        )
        return create_access_token(data, expires_delta=access_token_expires)

    async def get_current_user(
        self,
        token: str = Depends(oauth2_scheme),
        db: AsyncSession = None,
    ) -> User:
        """Get the current authenticated user."""
        credentials_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

        try:
            payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
            user_id: str = payload.get("sub")
            if user_id is None:
                raise credentials_exception
        except JWTError:
            raise credentials_exception

        result = await db.execute(select(User).where(User.id == int(user_id)))
        user = result.scalar_one_or_none()

        if user is None:
            raise credentials_exception

        return user