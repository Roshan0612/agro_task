"""
Application configuration
"""
import os
from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings"""
    
    # OpenAI Configuration
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = "gpt-4o-mini"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # Database Configuration
    DATABASE_URL: str = "sqlite+aiosqlite:///./codebase_qa.db"
    
    # Server Configuration
    BACKEND_PORT: int = 8000
    FRONTEND_PORT: int = 5173
    
    # Repository Processing Limits
    MAX_REPO_SIZE_MB: int = 5
    MAX_FILE_SIZE_KB: int = 500
    CHUNK_SIZE_LINES: int = 500
    
    # Vector Store Configuration
    FAISS_INDEX_PATH: str = "./data/faiss_index"
    TOP_K_RESULTS: int = 5
    
    # CORS Configuration
    CORS_ORIGINS: List[str] = ["http://localhost:5173", "http://localhost:3000"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
