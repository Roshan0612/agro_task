"""
Vector store service using FAISS
"""
import os
import logging
import pickle
from typing import List, Dict, Tuple
import numpy as np
import faiss

from app.services.file_processor import CodeChunk
from app.core.config import settings

logger = logging.getLogger(__name__)


class VectorStore:
    """FAISS-based vector store for code chunks"""
    
    def __init__(self, codebase_id: str):
        self.codebase_id = codebase_id
        self.index = None
        self.metadata = []  # List of chunk metadata
        self.dimension = 1536  # text-embedding-3-small dimension
        
        # Create storage directory
        self.storage_dir = os.path.join(settings.FAISS_INDEX_PATH, codebase_id)
        os.makedirs(self.storage_dir, exist_ok=True)
        
        self.index_path = os.path.join(self.storage_dir, "index.faiss")
        self.metadata_path = os.path.join(self.storage_dir, "metadata.pkl")
    
    def create_index(self, embeddings: np.ndarray, chunks: List[CodeChunk]):
        """
        Create FAISS index from embeddings
        
        Args:
            embeddings: numpy array of shape (n, dimension)
            chunks: list of CodeChunk objects
        """
        if len(embeddings) == 0:
            raise ValueError("No embeddings provided")
        
        # Create FAISS index
        self.index = faiss.IndexFlatL2(self.dimension)
        self.index.add(embeddings.astype('float32'))
        
        # Store metadata
        self.metadata = [chunk.to_dict() for chunk in chunks]
        
        logger.info(f"Created FAISS index with {len(embeddings)} vectors")
    
    def save(self):
        """Save index and metadata to disk"""
        if self.index is None:
            raise ValueError("No index to save")
        
        # Save FAISS index
        faiss.write_index(self.index, self.index_path)
        
        # Save metadata
        with open(self.metadata_path, 'wb') as f:
            pickle.dump(self.metadata, f)
        
        logger.info(f"Saved vector store to {self.storage_dir}")
    
    def load(self):
        """Load index and metadata from disk"""
        if not os.path.exists(self.index_path):
            raise FileNotFoundError(f"Index not found: {self.index_path}")
        
        # Load FAISS index
        self.index = faiss.read_index(self.index_path)
        
        # Load metadata
        with open(self.metadata_path, 'rb') as f:
            self.metadata = pickle.load(f)
        
        logger.info(f"Loaded vector store from {self.storage_dir}")
    
    def search(
        self,
        query_embedding: np.ndarray,
        k: int = None
    ) -> List[Tuple[Dict, float]]:
        """
        Search for similar code chunks
        
        Args:
            query_embedding: query vector of shape (dimension,)
            k: number of results to return
            
        Returns:
            List of (metadata_dict, distance) tuples
        """
        if self.index is None:
            raise ValueError("Index not initialized. Call load() or create_index() first")
        
        k = k or settings.TOP_K_RESULTS
        k = min(k, len(self.metadata))  # Don't exceed available chunks
        
        # Reshape query to (1, dimension)
        query = query_embedding.reshape(1, -1).astype('float32')
        
        # Search
        distances, indices = self.index.search(query, k)
        
        # Prepare results
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.metadata):
                results.append((self.metadata[idx], float(distance)))
        
        logger.info(f"Found {len(results)} results for query")
        return results
    
    @staticmethod
    def exists(codebase_id: str) -> bool:
        """Check if vector store exists for codebase"""
        storage_dir = os.path.join(settings.FAISS_INDEX_PATH, codebase_id)
        index_path = os.path.join(storage_dir, "index.faiss")
        return os.path.exists(index_path)
    
    @staticmethod
    def delete(codebase_id: str):
        """Delete vector store for codebase"""
        storage_dir = os.path.join(settings.FAISS_INDEX_PATH, codebase_id)
        if os.path.exists(storage_dir):
            import shutil
            shutil.rmtree(storage_dir)
            logger.info(f"Deleted vector store: {codebase_id}")
