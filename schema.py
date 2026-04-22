from typing import List
from pydantic import BaseModel, Field

class Formation(BaseModel):
    degree: str = Field(description="The degree or diploma name")
    institution: str = Field(description="The school or university name")
    date: str = Field(description="Date or duration of study")

class Experience(BaseModel):
    role: str = Field(description="Job title")
    company: str = Field(description="Anonymized company name or [COMPANY]")
    tasks: List[str] = Field(description="Bullet points of responsibilities")

class CVData(BaseModel):
    formation: List[Formation]
    skills: List[str]
    experience: List[Experience]