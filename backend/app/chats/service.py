from sqlalchemy import select, func, or_, delete
from sqlalchemy.ext.asyncio import AsyncSession
from app.chats.dependencies import get_chat_by_id
from app.chats.models import ChatMember, Chat
from fastapi import HTTPException, status
from sqlalchemy.orm import selectinload
from app.users.models import User


async def create_chat(
    session: AsyncSession, recipient_id: int, current_user: User
) -> Chat:
    if recipient_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Вы не можете создать такой чат",
        )

    user = await session.get(User, recipient_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Такого пользователя не существует",
        )

    """
    SELECT chat_id, COUNT(user_id)
    FROM chat_members
    WHERE user_id = 'current_user.id' or user_id = 'user.id'
    GROUP BY chat_id
    HAVING COUNT(user_id) = 2
    """

    stmt = (
        select(ChatMember.chat_id)
        .where(
            or_(ChatMember.user_id == user.id, ChatMember.user_id == current_user.id)
        )
        .group_by(ChatMember.chat_id)
        .having(func.count(ChatMember.user_id) == 2)
    )

    chat_id = await session.scalar(stmt)
    if chat_id:
        stmt = (
            select(Chat)
            .where(Chat.id == chat_id)
            .options(selectinload(Chat.participants))
        )
        chat = await session.scalar(stmt)
        return chat

    new_chat = Chat(participants=[user, current_user])
    session.add(new_chat)
    await session.commit()

    stmt = (
        select(Chat)
        .where(Chat.id == new_chat.id)
        .options(selectinload(Chat.participants))
    )

    return await session.scalar(stmt)


async def get_user_chats(session: AsyncSession, current_user: User) -> list[Chat]:
    stmt = (
        select(Chat)
        .join(ChatMember)
        .where(ChatMember.user_id == current_user.id)
        .options(selectinload(Chat.participants))
    )

    return list((await session.scalars(stmt)).all())


async def delete_chat(session: AsyncSession, current_user: User, chat_id: int) -> None:
    chat = await get_chat_by_id(session, current_user, chat_id)
    stmt = delete(Chat).where(Chat.id == chat.id)
    await session.execute(stmt)
    await session.commit()
