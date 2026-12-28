from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, ForeignKey, func
from app.users.models import User
from datetime import datetime
from app.db.base import Base

    
class ChatMember(Base):
    __tablename__ = 'chat_members'
    chat_id: Mapped[int] = mapped_column(
        ForeignKey('chats.id', ondelete='CASCADE'), 
        primary_key=True
    )
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), primary_key=True)

     
class Chat(Base):
    __tablename__ = 'chats'

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    participants: Mapped[list[User]] = relationship(
        secondary='chat_members'
    )

    messages: Mapped[list['Message']] = relationship(
        back_populates='chat', 
        cascade='all, delete-orphan'
    )

    def __repr__(self):
        return f'<Chat(id={self.id})>'