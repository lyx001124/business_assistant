from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.api.deps import get_db, get_settings_dep
from backend.config.settings import Settings
from backend.repositories.users import UserRepository
from backend.schemas.auth import LoginRequest, TokenResponse, UserOut
from backend.security import create_access_token, hash_password, verify_password


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
async def login(body: LoginRequest, db: AsyncSession = Depends(get_db), settings: Settings = Depends(get_settings_dep)) -> TokenResponse:
    user = await UserRepository(db).by_email(body.email)
    if user is None and not settings.auth_enabled and body.email == settings.demo_user_email.lower() and body.password == settings.demo_user_password:
        user = await UserRepository(db).create(body.email, hash_password(body.password))
    if user is None or not user.is_active or not verify_password(body.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="邮箱或密码错误")
    return TokenResponse(access_token=create_access_token(user.id, user.email, settings), user=UserOut(id=user.id, email=user.email))
