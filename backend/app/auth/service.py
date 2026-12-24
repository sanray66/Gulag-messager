from datetime import datetime, timedelta, timezone
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, HTTPException, status
from app.auth.schemas import UserLogin, UserRegister
from app.auth.security import hash_password, verify_password, encoded_jwt, decoded_jwt
from fastapi.security import APIKeyCookie
from sqlalchemy import select, or_
from app.db.base import get_db
from app.db import User
import jwt

cookie_scheme = APIKeyCookie(name="access_token", auto_error=False)


async def register_user(session: AsyncSession, data: UserRegister) -> User:
    stmt = select(User).where(
        or_(User.username == data.username, User.email == data.email)
    )

    result = await session.execute(stmt)
    existing_user = result.scalars().first()

    if existing_user is not None:
        if existing_user.email == data.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Пользователь с таким email уже существует",
            )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Пользователь с таким username уже существует",
        )

    new_user = User(
        username=data.username,
        email=data.email,
        hashed_password=hash_password(data.password),
    )

    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)
    return new_user


async def user_authorization(
    session: AsyncSession, data: UserLogin
) -> tuple[User, str]:
    stmt = select(User).where(User.email == data.email)
    result = await session.execute(stmt)
    existing_user = result.scalar_one_or_none()

    if existing_user is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Неверный email или пароль",
        )

    check_password = verify_password(data.password, existing_user.hashed_password)
    if not check_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Неверный email или пароль"
        )

    payload = {
        "sub": str(existing_user.id),
        "exp": datetime.now(timezone.utc) + timedelta(days=10),
    }

    token = encoded_jwt(payload)
    return existing_user, token





async def get_users(session: AsyncSession):
    stmt = select(User)
    result = await session.execute(stmt)
    users = result.scalars().all()
    users_list = []
    for u in users:
        user_data = {
            "name": u.username,
            "password": u.hashed_password,
            "email": u.email,
            "created_at": u.created_at,
        }
        users_list.append(user_data)
    return users_list
