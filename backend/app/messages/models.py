from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import DateTime, ForeignKey, func, Text, Index
from datetime import datetime
from app.db.base import Base

class Message(Base):
    __tablename__ = 'messages'

    id: Mapped[int] = mapped_column(primary_key=True)
    sender_id: Mapped[int] = mapped_column(ForeignKey('users.id'), index=True)
    chat_id: Mapped[int] = mapped_column(ForeignKey('chats.id', ondelete='CASCADE'))
    text: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    __table_args__ = (
        Index('ix_messages_chat_id_create_date', 'chat_id', 'created_at'),
    )
    
    chat: Mapped['Chat'] = relationship(back_populates='messages')
    sender: Mapped['User'] = relationship(back_populates='messages')

    def __repr__(self):
        return f'<Message(id={self.id}, sender_id={self.sender_id}, chat_id={self.chat_id})>'
    
