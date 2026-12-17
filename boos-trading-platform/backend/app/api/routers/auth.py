from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import (
    hash_password,
    verify_password,
    validate_password_format,
    create_access_token,
)
from app.core.config import settings
from app.models.user import User
from app.services.wallet_service import WalletService
from app.services.email_service import EmailService
from app.services.activity_logger import ActivityLogger

router = APIRouter(prefix="/auth", tags=["auth"])


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=8, pattern=r"^\d{8}$")
    full_name: str | None = None
    mobile: str | None = None
    national_id: str | None = None
    language: str = "fa"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    role: str
    language: str


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(data: RegisterRequest, db: AsyncSession = Depends(get_db)):
    if not validate_password_format(data.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Password must be exactly 8 numeric digits",
        )

    # Check existing email
    existing = await db.execute(select(User).where(User.email == data.email))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(
        email=data.email,
        hashed_password=hash_password(data.password),
        full_name=data.full_name,
        mobile=data.mobile,
        national_id=data.national_id,
        language=data.language,
        role="user",
    )
    db.add(user)
    await db.flush()

    # Allocate 100 virtual units
    wallet_service = WalletService(db)
    await wallet_service.allocate_initial_balance(user.id)

    # Activity log
    logger = ActivityLogger(db)
    await logger.log(user.id, "register", "user", user.id)

    # Email to admin
    email_service = EmailService()
    await email_service.send_new_user_notification(
        full_name=user.full_name,
        email=user.email,
        mobile=user.mobile,
        national_id=user.national_id,
        registered_at=datetime.now(timezone.utc).isoformat(),
    )

    token = create_access_token({"sub": str(user.id), "role": user.role})
    return TokenResponse(
        access_token=token,
        user_id=user.id,
        role=user.role,
        language=user.language,
    )


@router.post("/login", response_model=TokenResponse)
async def login(data: LoginRequest, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.email == data.email))
    user = result.scalar_one_or_none()

    if not user or not verify_password(data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
        )

    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account is disabled")

    token = create_access_token({"sub": str(user.id), "role": user.role})
    return TokenResponse(
        access_token=token,
        user_id=user.id,
        role=user.role,
        language=user.language,
    )
