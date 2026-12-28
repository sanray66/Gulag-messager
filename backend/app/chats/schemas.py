from pydantic import BaseModel, ConfigDict
from app.users.schemas import UserPublic
from datetime import datetime

class ChatCreate(BaseModel):
    recipient_id: int  

class ChatResponse(BaseModel):
    id: int
    created_at: datetime
    participants: list[UserPublic]

    model_config = ConfigDict(from_attributes=True)
