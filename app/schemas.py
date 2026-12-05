"""Request/response schemas for the HTTP API (pydantic only, no heavy imports)."""
from __future__ import annotations

from pydantic import BaseModel, Field

from app.retrieval import MAX_TOP_K


class QuestionRequest(BaseModel):
    question: str
    top_k: int = Field(
        default=5,
        ge=1,
        le=MAX_TOP_K,
        description=f"Number of chunks to retrieve (1 to {MAX_TOP_K}).",
    )
