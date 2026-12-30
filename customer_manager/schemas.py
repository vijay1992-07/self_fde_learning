from pydantic import BaseModel, EmailStr, Field

class CustomerCreate(BaseModel):
    name: str = Field (
        min_length = 1,
        str_strip_whitespace=True
    )
    email: EmailStr

class CustomerUpdate(BaseModel):
    email: EmailStr