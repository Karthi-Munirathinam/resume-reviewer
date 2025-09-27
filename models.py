from typing import List

# pydantic model for resume review
from pydantic import BaseModel, Field

class ResumeReview(BaseModel):
    name: str = Field(..., description="The name of the candidate")
    strengths: List[str] = Field(..., description="The strengths of the candidate")
    weaknesses: List[str] = Field(..., description="The weaknesses of the candidate")
    recommendations: List[str] = Field(..., description="The recommendations for the candidate")
