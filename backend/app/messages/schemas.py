from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime

class MessageCreate(BaseModel):
    text: str = Field(min_length=1, max_length=4000)


class MessageResponse(BaseModel):
    id: int
    sender_id: int 
    chat_id: int
    text: str 
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
