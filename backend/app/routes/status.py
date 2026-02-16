"""
Status routes for health checks
"""
import logging
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text

from app.core.database import get_db
from app.models.schemas import StatusResponse
from app.services.llm_service import test_llm_connection

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("", response_model=StatusResponse)
async def get_status(db: AsyncSession = Depends(get_db)):
    """
    Check system status
    """
    status = {
        "backend": "ok",
        "database": "ok",
        "llm": "ok",
        "details": {}
    }
    
    # Check database
    try:
        await db.execute(text("SELECT 1"))
        status["details"]["database"] = "Connected"
    except Exception as e:
        logger.error(f"Database check failed: {e}")
        status["database"] = "error"
        status["details"]["database"] = str(e)
    
    # Check LLM
    try:
        llm_ok = await test_llm_connection()
        if not llm_ok:
            status["llm"] = "error"
            status["details"]["llm"] = "Connection test failed"
        else:
            status["details"]["llm"] = "Connected"
    except Exception as e:
        logger.error(f"LLM check failed: {e}")
        status["llm"] = "error"
        status["details"]["llm"] = str(e)
    
    return StatusResponse(**status)
