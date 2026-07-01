from pydantic import BaseModel, Field
from typing import List


class PromptTemplate(BaseModel):
    name: str = Field(..., description="Unique identifier for the template")
    description: str = Field(..., description="Human-readable explanation of what the prompt does")
    input_variables: List[str] = Field(
        ..., description="List of all variables that must be provided at runtime"
    )
    template: str = Field(..., description="The prompt string using Jinja2 syntax")
