from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    name: str
    age: int = Field(..., ge=0)
    email: EmailStr

class UserResponse(BaseModel):
    id: int
    name: str
    age: int
    email: EmailStr

    class Config:
        from_attributes = True
