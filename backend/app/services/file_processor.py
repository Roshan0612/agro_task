"""
File processing service for extracting and chunking code
"""
import os
import re
import logging
import zipfile
import shutil
from pathlib import Path
from typing import List, Dict, Tuple
import tempfile

from app.core.config import settings

logger = logging.getLogger(__name__)

# Supported file extensions
SUPPORTED_EXTENSIONS = {'.js', '.ts', '.tsx', '.jsx', '.py', '.go', '.java', '.rs'}

# Directories to ignore
IGNORE_DIRS = {
    'node_modules', '.git', 'dist', 'build', '__pycache__', 
    'venv', 'env', '.venv', 'target', 'out', '.next'
}

# File patterns to ignore
IGNORE_PATTERNS = {
    r'\.min\.js$',
    r'\.bundle\.js$',
    r'\.map$',
    r'\.lock$',
    r'package-lock\.json$',
    r'yarn\.lock$',
}


class CodeChunk:
    """Represents a chunk of code"""
    def __init__(
        self,
        file_path: str,
        start_line: int,
        end_line: int,
        content: str,
        chunk_id: str = None
    ):
        self.file_path = file_path
        self.start_line = start_line
        self.end_line = end_line
        self.content = content
        self.chunk_id = chunk_id or f"{file_path}:{start_line}-{end_line}"
    
    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            'file_path': self.file_path,
            'start_line': self.start_line,
            'end_line': self.end_line,
            'content': self.content,
            'chunk_id': self.chunk_id
        }


def should_process_file(file_path: Path) -> bool:
    """Check if file should be processed"""
    # Check extension
    if file_path.suffix not in SUPPORTED_EXTENSIONS:
        return False
    
    # Check ignore patterns
    file_name = file_path.name
    for pattern in IGNORE_PATTERNS:
        if re.search(pattern, file_name):
            return False
    
    # Check file size
    try:
        size_kb = file_path.stat().st_size / 1024
        if size_kb > settings.MAX_FILE_SIZE_KB:
            logger.warning(f"File too large: {file_path} ({size_kb:.1f} KB)")
            return False
    except Exception as e:
        logger.error(f"Error checking file size: {e}")
        return False
    
    return True


def extract_zip(zip_path: str, extract_to: str) -> str:
    """Extract ZIP file and return extraction path"""
    try:
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)
        logger.info(f"Extracted ZIP to {extract_to}")
        return extract_to
    except Exception as e:
        logger.error(f"Error extracting ZIP: {e}")
        raise ValueError(f"Failed to extract ZIP file: {e}")


def get_directory_size(directory: str) -> float:
    """Get total size of directory in MB"""
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(directory):
        # Remove ignored directories from traversal
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            try:
                total_size += os.path.getsize(filepath)
            except Exception:
                pass
    
    return total_size / (1024 * 1024)  # Convert to MB


def chunk_file(file_path: Path, base_path: Path) -> List[CodeChunk]:
    """Chunk a single file into smaller pieces"""
    chunks = []
    
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
        
        # Get relative path
        relative_path = str(file_path.relative_to(base_path)).replace('\\', '/')
        
        # Chunk by line count
        chunk_size = settings.CHUNK_SIZE_LINES
        total_lines = len(lines)
        
        for start_idx in range(0, total_lines, chunk_size):
            end_idx = min(start_idx + chunk_size, total_lines)
            chunk_content = ''.join(lines[start_idx:end_idx])
            
            # Skip empty chunks
            if not chunk_content.strip():
                continue
            
            chunk = CodeChunk(
                file_path=relative_path,
                start_line=start_idx + 1,  # 1-indexed
                end_line=end_idx,
                content=chunk_content
            )
            chunks.append(chunk)
        
        logger.info(f"Chunked {relative_path}: {len(chunks)} chunks")
    
    except Exception as e:
        logger.error(f"Error chunking file {file_path}: {e}")
    
    return chunks


def process_directory(directory: str) -> Tuple[List[CodeChunk], int]:
    """Process directory and extract code chunks"""
    chunks = []
    file_count = 0
    base_path = Path(directory)
    
    # Check total size
    total_size_mb = get_directory_size(directory)
    if total_size_mb > settings.MAX_REPO_SIZE_MB:
        raise ValueError(
            f"Repository too large: {total_size_mb:.2f} MB "
            f"(max: {settings.MAX_REPO_SIZE_MB} MB)"
        )
    
    logger.info(f"Processing directory: {directory} ({total_size_mb:.2f} MB)")
    
    # Walk through directory
    for root, dirs, files in os.walk(directory):
        # Remove ignored directories from traversal
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]
        
        for filename in files:
            file_path = Path(root) / filename
            
            if should_process_file(file_path):
                file_chunks = chunk_file(file_path, base_path)
                chunks.extend(file_chunks)
                file_count += 1
    
    logger.info(f"Processed {file_count} files, created {len(chunks)} chunks")
    
    if not chunks:
        raise ValueError("No processable code files found in the repository")
    
    return chunks, file_count


def process_zip_file(zip_path: str) -> Tuple[List[CodeChunk], int, str]:
    """Process uploaded ZIP file"""
    # Create temporary directory for extraction
    temp_dir = tempfile.mkdtemp(prefix="codebase_")
    
    try:
        # Extract ZIP
        extract_zip(zip_path, temp_dir)
        
        # Process extracted files
        chunks, file_count = process_directory(temp_dir)
        
        return chunks, file_count, temp_dir
    
    except Exception as e:
        # Clean up on error
        if os.path.exists(temp_dir):
            shutil.rmtree(temp_dir, ignore_errors=True)
        raise e
