from pydantic import BaseModel, EmailStr, Field, field_validator, model_validator
from typing import Optional, Dict, List
import re

class User(BaseModel):
    name: str = ""
    email: Optional[EmailStr] = None
    phone_number: Optional[str] = None
    password: str = Field(..., min_length=8, max_length=64)
    friends: List[str] = Field(default_factory=list)  

    @field_validator("password")
    @classmethod
    def strong_password(cls, value: str) -> str:
        if not re.search(r"[A-Z]", value):
            raise ValueError("Password must contain an uppercase letter")
        if not re.search(r"[a-z]", value):
            raise ValueError("Password must contain a lowercase letter")
        if not re.search(r"[0-9]", value):
            raise ValueError("Password must contain a number.")
        return value

    @model_validator(mode="after")
    def validate_email_or_phone(cls, values):
        if not values.email and not values.phone_number:
            raise ValueError("Either email or phone_number must be provided.")
        return values
    
class AddFriend(BaseModel):
    token: str
    username: str