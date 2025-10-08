# schemas.py
# ============================================
from pydantic import BaseModel, Field
from typing import List, Optional

class QueryRequest(BaseModel):
    question: str = Field(..., description="The question to ask the AI tutor")
    top_k: int = Field(default=5, ge=1, le=20, description="Number of documents to retrieve")

class ChatRequest(BaseModel):
    message: str = Field(..., description="The chat message")
    conversation_id: Optional[str] = Field(default=None, description="Unique conversation identifier")
    top_k: int = Field(default=5, ge=1, le=20, description="Number of documents to retrieve")

class AnswerResponse(BaseModel):
    answer: str = Field(..., description="The AI-generated answer")
    sources: List[str] = Field(default=[], description="List of source documents used")
    emotion: str = Field(default="neutral", description="Detected emotion for TTS")


