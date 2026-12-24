from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends, Response, status
from app.auth.schemas import UserLogin, UserRegister
from app.auth.dependencies import CurrentUser
from app.users.schemas import UserResponse
from app.db.base import get_db
from app.auth.service import (
    register_user, 
    user_authorization, 
    get_users,
)
from app.db import User

router = APIRouter(
    tags=['Auth']
)

@router.post('/register', response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(data: UserRegister, session: AsyncSession = Depends(get_db)):
    return await register_user(session, data)


@router.post('/login', response_model=UserResponse)
async def login(
    data: UserLogin,
    response: Response,
    session: AsyncSession = Depends(get_db)
):
    user, token = await user_authorization(session, data)
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        samesite="lax",
        secure=False,
        max_age=864000
    )
    return user

@router.get('/secret_info_user', response_model=UserResponse)
async def get_secret_info(
    current_user: CurrentUser,
):
    return current_user

@router.get('/users')
async def get_all_users(session: AsyncSession = Depends(get_db)):
    return await get_users(session)

