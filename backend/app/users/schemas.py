from pydantic import BaseModel, Field, EmailStr, ConfigDict
from datetime import datetime

class UserBase(BaseModel):
    username: str = Field(min_length=2, max_length=30)

class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)
    email: EmailStr = Field(max_length=254)

class UserResponse(UserBase):
    id: int 
    email: EmailStr = Field(max_length=254)
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

class UserPublic(UserBase):
    id: int

    model_config = ConfigDict(from_attributes=True)