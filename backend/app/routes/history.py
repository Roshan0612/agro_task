"""
History routes for retrieving past queries
"""
import logging
import json
from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db, QueryHistory
from app.models.schemas import HistoryItem, CodeSource

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("", response_model=List[HistoryItem])
async def get_history(
    limit: int = 10,
    db: AsyncSession = Depends(get_db)
):
    """
    Get query history (last N queries)
    """
    try:
        # Query database for recent history
        result = await db.execute(
            select(QueryHistory)
            .order_by(QueryHistory.timestamp.desc())
            .limit(limit)
        )
        history_records = result.scalars().all()
        
        # Convert to response format
        history_items = []
        for record in history_records:
            # Parse sources JSON
            sources = []
            if record.sources:
                try:
                    sources_data = json.loads(record.sources)
                    sources = [CodeSource(**s) for s in sources_data]
                except Exception as e:
                    logger.error(f"Error parsing sources: {e}")
            
            history_items.append(
                HistoryItem(
                    id=record.id,
                    question=record.question,
                    answer=record.answer,
                    sources=sources,
                    timestamp=record.timestamp,
                    codebase_id=record.codebase_id
                )
            )
        
        logger.info(f"Retrieved {len(history_items)} history items")
        return history_items
    
    except Exception as e:
        logger.error(f"Error retrieving history: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving history: {str(e)}"
        )


@router.delete("/{history_id}")
async def delete_history_item(
    history_id: int,
    db: AsyncSession = Depends(get_db)
):
    """
    Delete a specific history item
    """
    try:
        result = await db.execute(
            select(QueryHistory).where(QueryHistory.id == history_id)
        )
        item = result.scalar_one_or_none()
        
        if not item:
            raise HTTPException(status_code=404, detail="History item not found")
        
        await db.delete(item)
        await db.commit()
        
        logger.info(f"Deleted history item: {history_id}")
        return {"message": "History item deleted"}
    
    except HTTPException:
        raise
    
    except Exception as e:
        logger.error(f"Error deleting history item: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error deleting history item: {str(e)}"
        )


@router.delete("")
async def clear_history(db: AsyncSession = Depends(get_db)):
    """
    Clear all history
    """
    try:
        result = await db.execute(select(QueryHistory))
        items = result.scalars().all()
        
        for item in items:
            await db.delete(item)
        
        await db.commit()
        
        logger.info("Cleared all history")
        return {"message": "All history cleared"}
    
    except Exception as e:
        logger.error(f"Error clearing history: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error clearing history: {str(e)}"
        )
