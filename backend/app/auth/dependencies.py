from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, HTTPException, status
from app.auth.security import decoded_jwt
from fastapi.security import APIKeyCookie
from app.db.base import get_db
from typing import Annotated
from app.db import User
import jwt

cookie_scheme = APIKeyCookie(name="access_token", auto_error=False)


async def get_current_user(
    session: AsyncSession = Depends(get_db), token: str | None = Depends(cookie_scheme)
) -> User:
    if token is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Что-то не так с вашим cookie",
        )

    try:
        payload = decoded_jwt(token)
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Токен недействителен или истек",
        )

    user_id = payload.get("sub")
    user = await session.get(User, int(user_id))
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Пользователь не найден"
        )

    return user

CurrentUser = Annotated[User, Depends(get_current_user)]