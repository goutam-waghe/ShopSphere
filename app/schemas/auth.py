# write  pydantic models-data validation mean api se aane wale data ko validate krna mean check krna if validation fail hoti h toh 422unproceeable entity response denga

from pydantic import BaseModel, EmailStr, ConfigDict, Field
from typing import Optional


# Register request
class RegisterSchema(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8)
    phone: Optional[str] = None


# Login request
class LoginSchema(BaseModel):
    email: EmailStr
    password: str


# User response
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: Optional[str] = None
    is_active: bool
    is_verified: bool

    model_config = ConfigDict(from_attributes=True)


# Token response
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
