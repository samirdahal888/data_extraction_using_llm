from typing import Optional

from sqlmodel import Field, SQLModel


class Userdata(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(..., description="Name of the person")
    age: int = Field(..., description="Age of the person")
    salary: float = Field(..., description="Salary of the person")
    experience: int = Field(..., description="Years of experience")
    skills: str = Field(
        ..., description="JSON string of skills list"
    )  # Store as JSON string
