# app/schemas.py
from pydantic import BaseModel, Field, validator
from typing import List, Dict, Any, Optional

class AcademicMetadata(BaseModel):
    country: str = Field(..., description="Target country of the institution.")
    degree: str = Field(..., description="Degree type: Bachelor, Master, PhD, or Mixed.")
    discipline: str = Field(..., description="Primary academic field.")
    min_toefl: Optional[int] = Field(None, ge=0, le=120, description="Minimum TOEFL iBT score required.")
    min_ielts: Optional[float] = Field(None, ge=0.0, le=9.0, description="Minimum IELTS band score required.")
    funding_type: str = Field("Tuition-Based", description="Funding tier: Fully-Funded, Partial, or Tuition-Based.")

    @validator('funding_type')
    def validate_funding(cls, v):
        allowed = {"Fully-Funded", "Partial", "Tuition-Based"}
        if v not in allowed:
            raise ValueError(f"funding_type must be one of {allowed}")
        return v

class AcademicDocument(BaseModel):
    id: str = Field(..., description="Unique alphanumeric identifier.")
    title: str = Field(..., description="Descriptive title of the program or scholarship.")
    content: str = Field(..., description="The core text chunk that will be vectorized.")
    metadata: AcademicMetadata

class QueryRequest(BaseModel):
    student_profile: str = Field(..., min_length=10, description="Raw statement of student goals and metrics.")
    preferred_country: Optional[str] = Field(None, description="Optional hard filter for vector search.")
    top_k: int = Field(3, ge=1, le=10, description="Number of context records to retrieve.")

class RecommendationItem(BaseModel):
    id: str
    title: str
    context_excerpt: str
    metadata: Dict[str, Any]

class PathFinderResponse(BaseModel):
    query_id: str
    cached: bool
    recommendations: List[RecommendationItem]
    llm_synthesis: str