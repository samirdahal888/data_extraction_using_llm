from pydantic import BaseModel, Field


class llmoutput(BaseModel):
    # define the fields for the LLM output fileds are name,age, salary, experience, and skills
    name: str = Field(..., description="Name of the person")
    age: int = Field(..., description="Age of the person")
    salary: float = Field(..., description="Salary of the person")
    experience: int = Field(
        ...,
        description="Years of experience, it may be in months you have to calculate it in years from the months",
    )
    skills: list[str] = Field(..., description="List of skills")
