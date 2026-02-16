"""
Upload routes for ZIP files and GitHub repositories
"""
import os
import logging
import shutil
import hashlib
from datetime import datetime
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db, CodebaseMetadata
from app.models.schemas import UploadResponse, GitHubRequest
from app.services.file_processor import process_zip_file
from app.services.github_service import clone_github_repo, extract_repo_name
from app.services.vector_store import VectorStore
from app.services.llm_service import create_embeddings_batch

logger = logging.getLogger(__name__)
router = APIRouter()


def generate_codebase_id(source: str) -> str:
    """Generate unique codebase ID"""
    timestamp = datetime.utcnow().isoformat()
    return hashlib.md5(f"{source}_{timestamp}".encode()).hexdigest()[:16]


@router.post("/zip", response_model=UploadResponse)
async def upload_zip(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    """
    Upload and process a ZIP file containing code
    """
    temp_zip_path = None
    temp_extract_dir = None
    
    try:
        # Validate file
        if not file.filename.endswith('.zip'):
            raise HTTPException(status_code=400, detail="Only ZIP files are supported")
        
        # Save uploaded file
        temp_zip_path = f"temp/{file.filename}"
        os.makedirs("temp", exist_ok=True)
        
        with open(temp_zip_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        logger.info(f"Saved uploaded ZIP: {temp_zip_path}")
        
        # Process ZIP file
        chunks, file_count, temp_extract_dir = process_zip_file(temp_zip_path)
        
        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No valid code files found in ZIP"
            )
        
        # Generate codebase ID
        codebase_id = generate_codebase_id(file.filename)
        
        # Create embeddings
        logger.info("Creating embeddings...")
        texts = [chunk.content for chunk in chunks]
        embeddings = await create_embeddings_batch(texts)
        
        # Create and save vector store
        vector_store = VectorStore(codebase_id)
        vector_store.create_index(embeddings, chunks)
        vector_store.save()
        
        # Save metadata to database
        metadata = CodebaseMetadata(
            codebase_id=codebase_id,
            source_type="zip",
            source_url=file.filename,
            file_count=file_count,
            total_chunks=len(chunks),
            created_at=datetime.utcnow()
        )
        db.add(metadata)
        await db.commit()
        
        logger.info(f"Successfully processed codebase: {codebase_id}")
        
        return UploadResponse(
            codebase_id=codebase_id,
            message="Codebase processed successfully",
            file_count=file_count,
            total_chunks=len(chunks)
        )
    
    except HTTPException:
        raise
    
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    
    except Exception as e:
        logger.error(f"Error processing ZIP: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Error processing ZIP: {str(e)}")
    
    finally:
        # Cleanup
        if temp_zip_path and os.path.exists(temp_zip_path):
            os.remove(temp_zip_path)
        if temp_extract_dir and os.path.exists(temp_extract_dir):
            shutil.rmtree(temp_extract_dir, ignore_errors=True)


@router.post("/github", response_model=UploadResponse)
async def upload_github(
    request: GitHubRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Clone and process a GitHub repository
    """
    temp_clone_dir = None
    
    try:
        repo_url = request.repo_url
        logger.info(f"Processing GitHub repo: {repo_url}")
        
        # Clone and process repository
        chunks, file_count, temp_clone_dir = clone_github_repo(repo_url)
        
        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="No valid code files found in repository"
            )
        
        # Generate codebase ID
        repo_name = extract_repo_name(repo_url)
        codebase_id = generate_codebase_id(repo_name)
        
        # Create embeddings
        logger.info("Creating embeddings...")
        texts = [chunk.content for chunk in chunks]
        embeddings = await create_embeddings_batch(texts)
        
        # Create and save vector store
        vector_store = VectorStore(codebase_id)
        vector_store.create_index(embeddings, chunks)
        vector_store.save()
        
        # Save metadata to database
        metadata = CodebaseMetadata(
            codebase_id=codebase_id,
            source_type="github",
            source_url=repo_url,
            file_count=file_count,
            total_chunks=len(chunks),
            created_at=datetime.utcnow()
        )
        db.add(metadata)
        await db.commit()
        
        logger.info(f"Successfully processed GitHub repo: {codebase_id}")
        
        return UploadResponse(
            codebase_id=codebase_id,
            message="GitHub repository processed successfully",
            file_count=file_count,
            total_chunks=len(chunks)
        )
    
    except HTTPException:
        raise
    
    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    
    except Exception as e:
        logger.error(f"Error processing GitHub repo: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error processing GitHub repository: {str(e)}"
        )
    
    finally:
        # Cleanup
        if temp_clone_dir and os.path.exists(temp_clone_dir):
            shutil.rmtree(temp_clone_dir, ignore_errors=True)
