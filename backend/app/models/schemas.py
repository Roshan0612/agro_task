"""
Pydantic models for API requests and responses
"""
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class CodeSource(BaseModel):
    """Code source reference"""
    file_path: str
    start_line: int
    end_line: int
    snippet: str


class QueryRequest(BaseModel):
    """Query request model"""
    question: str = Field(..., min_length=1, max_length=1000)
    codebase_id: Optional[str] = None


class QueryResponse(BaseModel):
    """Query response model"""
    answer: str
    sources: List[CodeSource]
    codebase_id: Optional[str] = None


class HistoryItem(BaseModel):
    """History item model"""
    id: int
    question: str
    answer: str
    sources: List[CodeSource]
    timestamp: datetime
    codebase_id: Optional[str] = None

    class Config:
        from_attributes = True


class UploadResponse(BaseModel):
    """Upload response model"""
    codebase_id: str
    message: str
    file_count: int
    total_chunks: int


class GitHubRequest(BaseModel):
    """GitHub repository request"""
    repo_url: str = Field(..., pattern=r"^https://github\.com/[\w\-]+/[\w\-\.]+$")


class StatusResponse(BaseModel):
    """Status response model"""
    backend: str
    database: str
    llm: str
    details: Optional[dict] = None
