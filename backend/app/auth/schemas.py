from pydantic import BaseModel, Field, EmailStr

class UserRegister(BaseModel):
    username: str = Field(min_length=2, max_length=30)
    email: EmailStr = Field(max_length=254)
    password: str = Field(min_length=8, max_length=128)

class UserLogin(BaseModel):
    email: EmailStr = Field(max_length=254)
    password: str = Field(max_length=128)


