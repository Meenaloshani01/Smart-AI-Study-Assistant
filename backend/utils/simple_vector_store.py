"""
Simple Vector Store Implementation
A lightweight alternative to FAISS for document storage and retrieval
"""

import json
import logging
from typing import List, Dict, Any, Optional, Tuple
from utils.exceptions import VectorStoreError
from config import Config

logger = logging.getLogger(__name__)

class SimpleVectorStore:
    """Simple in-memory vector store for document chunks and embeddings"""
    
    def __init__(self):
        self.documents: List[Dict[str, Any]] = []
        self.metadata: List[Dict[str, Any]] = []
        
    def add_documents(self, texts: List[str], metadatas: List[Dict[str, Any]] = None) -> bool:
        """Add documents to the vector store"""
        try:
            if metadatas is None:
                metadatas = [{}] * len(texts)
                
            # Store documents without embeddings for now
            for i, (text, metadata) in enumerate(zip(texts, metadatas)):
                doc_id = len(self.documents)
                
                self.documents.append({
                    'id': doc_id,
                    'text': text,
                    'metadata': metadata
                })
                self.metadata.append(metadata)
                
            logger.info(f"Added {len(texts)} documents to vector store")
            return True
            
        except Exception as e:
            logger.error(f"Error adding documents to vector store: {e}")
            return False
    
    def similarity_search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        """Search for similar documents using simple text matching"""
        try:
            if not self.documents:
                return []
                
            # Simple keyword matching for now
            query_lower = query.lower()
            results = []
            
            for doc in self.documents:
                text_lower = doc['text'].lower()
                # Simple scoring based on keyword matches
                score = 0
                for word in query_lower.split():
                    if word in text_lower:
                        score += 1
                
                if score > 0:
                    results.append({
                        'text': doc['text'],
                        'metadata': doc['metadata'],
                        'similarity': score / len(query_lower.split())
                    })
            
            # Sort by score and return top k
            results.sort(key=lambda x: x['similarity'], reverse=True)
            return results[:k]
            
        except Exception as e:
            logger.error(f"Error in similarity search: {e}")
            return []
    
    def get_stats(self) -> Dict[str, int]:
        """Get statistics about the vector store"""
        return {
            'total_documents': len(self.documents),
            'total_chunks': len(self.documents)
        }
    
    def clear(self) -> bool:
        """Clear all documents from the vector store"""
        try:
            self.documents.clear()
            self.metadata.clear()
            logger.info("Vector store cleared")
            return True
        except Exception as e:
            logger.error(f"Error clearing vector store: {e}")
            return False

# Global instance
_vector_store = None

def get_vector_store() -> SimpleVectorStore:
    """Get the global vector store instance"""
    global _vector_store
    if _vector_store is None:
        _vector_store = SimpleVectorStore()
    return _vector_store