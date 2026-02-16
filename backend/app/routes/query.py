"""
Query routes for asking questions about code
"""
import logging
import json
from datetime import datetime
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db, QueryHistory, CodebaseMetadata
from app.models.schemas import QueryRequest, QueryResponse, CodeSource
from app.services.vector_store import VectorStore
from app.services.llm_service import create_embedding, answer_question

logger = logging.getLogger(__name__)
router = APIRouter()


async def get_latest_codebase_id(db: AsyncSession) -> str:
    """Get the most recently uploaded codebase ID"""
    result = await db.execute(
        select(CodebaseMetadata)
        .order_by(CodebaseMetadata.created_at.desc())
        .limit(1)
    )
    metadata = result.scalar_one_or_none()
    
    if not metadata:
        raise HTTPException(
            status_code=404,
            detail="No codebase found. Please upload a codebase first."
        )
    
    return metadata.codebase_id


@router.post("", response_model=QueryResponse)
async def query_codebase(
    request: QueryRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Ask a question about the codebase
    """
    try:
        question = request.question.strip()
        
        if not question:
            raise HTTPException(status_code=400, detail="Question cannot be empty")
        
        # Get codebase ID
        codebase_id = request.codebase_id
        if not codebase_id:
            codebase_id = await get_latest_codebase_id(db)
        
        logger.info(f"Processing query for codebase: {codebase_id}")
        
        # Load vector store
        if not VectorStore.exists(codebase_id):
            raise HTTPException(
                status_code=404,
                detail=f"Codebase not found: {codebase_id}"
            )
        
        vector_store = VectorStore(codebase_id)
        vector_store.load()
        
        # Create query embedding
        logger.info("Creating query embedding...")
        query_embedding = await create_embedding(question)
        
        # Search for relevant chunks
        logger.info("Searching for relevant code...")
        results = vector_store.search(query_embedding)
        
        if not results:
            # No relevant code found
            answer_text = "Not found in provided code."
            sources = []
        else:
            # Prepare snippets for LLM
            snippets = [metadata for metadata, _ in results]
            
            # Get answer from LLM
            logger.info("Generating answer...")
            llm_response = await answer_question(question, snippets)
            
            answer_text = llm_response["answer"]
            sources = [
                CodeSource(**source)
                for source in llm_response.get("sources", [])
            ]
        
        # Save to history
        sources_json = json.dumps([s.model_dump() for s in sources])
        history_entry = QueryHistory(
            question=question,
            answer=answer_text,
            sources=sources_json,
            codebase_id=codebase_id,
            timestamp=datetime.utcnow()
        )
        db.add(history_entry)
        await db.commit()
        
        logger.info("Query completed successfully")
        
        return QueryResponse(
            answer=answer_text,
            sources=sources,
            codebase_id=codebase_id
        )
    
    except HTTPException:
        raise
    
    except Exception as e:
        logger.error(f"Error processing query: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error processing query: {str(e)}"
        )
