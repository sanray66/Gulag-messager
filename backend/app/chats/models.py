from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, ForeignKey, func
from datetime import datetime
from app.db.base import Base

class Chat(Base):
    __tablename__ = 'chats'

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    messages: Mapped[list['Message']] = relationship(back_populates='chat')

    def __repr__(self):
        return f'<Chat(id={self.id})>'
    
class ChatMember(Base):
    __tablename__ = 'chat_members'
    chat_id: Mapped[int] = mapped_column(ForeignKey('chats.id'), primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), primary_key=True)

     
