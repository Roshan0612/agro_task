"""
GitHub repository cloning service
"""
import os
import logging
import tempfile
import shutil
from typing import Tuple, List
import git

from app.services.file_processor import process_directory, CodeChunk
from app.core.config import settings

logger = logging.getLogger(__name__)


def clone_github_repo(repo_url: str) -> Tuple[List[CodeChunk], int, str]:
    """
    Clone a GitHub repository and process it
    
    Args:
        repo_url: GitHub repository URL
        
    Returns:
        Tuple of (chunks, file_count, temp_directory)
    """
    temp_dir = tempfile.mkdtemp(prefix="github_repo_")
    
    try:
        logger.info(f"Cloning repository: {repo_url}")
        
        # Clone repository
        git.Repo.clone_from(
            repo_url,
            temp_dir,
            depth=1,  # Shallow clone for speed
            single_branch=True
        )
        
        logger.info(f"Repository cloned to: {temp_dir}")
        
        # Process the cloned repository
        chunks, file_count = process_directory(temp_dir)
        
        return chunks, file_count, temp_dir
    
    except git.exc.GitCommandError as e:
        logger.error(f"Git clone error: {e}")
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)
        raise ValueError(f"Failed to clone repository: {e}")
    
    except Exception as e:
        logger.error(f"Error processing GitHub repo: {e}")
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)
        raise e


def extract_repo_name(repo_url: str) -> str:
    """Extract repository name from URL"""
    # https://github.com/owner/repo -> owner/repo
    parts = repo_url.rstrip('/').split('/')
    if len(parts) >= 2:
        return f"{parts[-2]}/{parts[-1].replace('.git', '')}"
    return repo_url
