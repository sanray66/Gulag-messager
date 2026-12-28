from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends, status
from app.chats.schemas import ChatResponse, ChatCreate
from app.auth.dependencies import CurrentUser
from app.db.base import get_db
from app.chats.service import (
    create_chat,
    delete_chat,
    get_user_chats,
)

router = APIRouter(
    tags=['Chats']
)

@router.post('/create_chat', response_model=ChatResponse)
async def create_new_chat(
    data: ChatCreate, 
    current_user: CurrentUser,
    session: AsyncSession = Depends(get_db)
):
    return await create_chat(session, data.recipient_id, current_user)


@router.get('/get_chats', response_model=list[ChatResponse])
async def get_chats(
    current_user: CurrentUser,
    session: AsyncSession = Depends(get_db)
):
    return await get_user_chats(session, current_user)

@router.delete('/delete_chat/{chat_id}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_chats(
    chat_id: int,
    current_user: CurrentUser,
    session: AsyncSession = Depends(get_db)
):
    return await delete_chat(session, current_user, chat_id)