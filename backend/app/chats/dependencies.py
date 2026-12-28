from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from sqlalchemy.orm import selectinload
from app.users.models import User
from app.chats.models import Chat
from sqlalchemy import select


async def get_chat_by_id(
    session: AsyncSession, current_user: User, chat_id: int
) -> Chat:
    stmt = (
        select(Chat)
        .where(Chat.id == chat_id)
        .options(
            selectinload(Chat.participants)
        )
    )
    chat = await session.scalar(stmt)

    if chat is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Такого чата нет"
        )

    ids_users = [user.id for user in chat.participants]
    if current_user.id not in ids_users:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="У вас нет доступа к этому чату",
        )

    return chat
