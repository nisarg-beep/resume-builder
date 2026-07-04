from pydantic import BaseModel, EmailStr, Field
from typing import List


class ResumeRequest(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=20)
    location: str = Field(..., min_length=2, max_length=100)

    education: str = Field(..., min_length=10)

    skills: List[str] = Field(..., min_length=1)

    experience: str = Field(..., min_length=10)

    projects: str = Field(..., min_length=10)

    template_name: str = Field(..., pattern="^(modern|professional|minimal)$")