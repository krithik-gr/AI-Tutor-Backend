# vectorstore.py
# ============================================
from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Dict
import os

class VectorStore:
    """Simple vector store for document retrieval using embeddings."""
    
    def __init__(self, model_name: str = None):
        """Initialize the vector store with a sentence embedding model."""
        model_name = model_name or os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
        print(f"🔧 Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)
        self.documents: List[Dict[str, str]] = []
        self.embeddings: np.ndarray | None = None
        
    def add_documents(self, docs: List[Dict[str, str]]):
        """
        Add and encode documents to the vector store.
        
        Args:
            docs: List of dicts with 'text' and optional 'source' keys
        """
        if not docs:
            print("⚠️ No documents provided to add.")
            return
        
        self.documents = docs
        texts = [d.get("text", "") for d in docs]
        print(f"📚 Encoding {len(texts)} documents...")
        self.embeddings = self.model.encode(texts)
        print(f"✅ Documents indexed successfully!")
        
    def search(self, query: str, top_k: int = 5) -> List[Dict]:
        """
        Retrieve the top-k most relevant documents for a query.
        
        Args:
            query: Search query string
            top_k: Number of top results to return
            
        Returns:
            List of relevant documents
        """
        if not self.documents or self.embeddings is None:
            print("⚠️ No documents in vector store.")
            return []
        
        # Encode query
        query_embedding = self.model.encode([query])[0]
        
        # Compute cosine similarities
        similarities = self.embeddings @ query_embedding
        if np.linalg.norm(query_embedding) != 0:
            similarities = similarities / (np.linalg.norm(self.embeddings, axis=1) * np.linalg.norm(query_embedding) + 1e-10)
        
        # Get top-k indices
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        
        # Return corresponding documents
        return [self.documents[i] for i in top_indices]
