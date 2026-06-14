# app/vector_engine.py
from typing import List, Optional
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
# Modern, non-deprecated import path from langchain-huggingface
from langchain_huggingface import HuggingFaceEmbeddings
from app.data_store import MOCK_ACADEMIC_DATA

class VectorEngineManager:
    def __init__(self):
        # Initialize a real, production-grade local transformer embedding model
        # This will auto-download the model files on the first boot
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        self.vector_store = None
        self.initialize_vector_db()

    def initialize_vector_db(self):
        """Pre-populates the in-memory FAISS database with our structural mock entries."""
        documents = []
        for item in MOCK_ACADEMIC_DATA:
            doc = Document(
                page_content=item["content"],
                metadata={
                    "id": item["id"],
                    "title": item["title"],
                    "country": item["metadata"]["country"],
                    "degree": item["metadata"]["degree"],
                    "discipline": item["metadata"]["discipline"],
                    "min_toefl": item["metadata"]["min_toefl"],
                    "min_ielts": item["metadata"]["min_ielts"],
                    "funding_type": item["metadata"]["funding_type"]
                }
            )
            documents.append(doc)
            
        # Build the real FAISS vector matrix using true mathematical embeddings
        self.vector_store = FAISS.from_documents(documents, self.embeddings)

    def search_context(self, query: str, top_k: int, country_filter: Optional[str] = None) -> List[Document]:
        """
        Executes semantic search against the FAISS index.
        Applies a clean structural dictionary filter if specified.
        """
        filter_dict = {"country": country_filter} if country_filter else None
        
        # Perform real vector distance operations
        docs = self.vector_store.similarity_search(
            query, 
            k=top_k, 
            filter=filter_dict
        )
        return docs

# Instantiate the engine globally
vector_manager = VectorEngineManager()