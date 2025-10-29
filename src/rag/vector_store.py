# -*- coding: utf-8 -*-
import chromadb
from src.rag.embedding import EmbeddingManager
import uuid

class VectorStoreManager:
    def __init__(self, persist_directory="./vector_store"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection("telegram_bot_api_docs")
        self.embedding_manager = EmbeddingManager()
    
    def add_documents(self, documents, metadatas=None):
        """Add documents to vector database"""
        embeddings = self.embedding_manager.get_embeddings(documents).tolist()
        ids = [str(uuid.uuid4()) for _ in range(len(documents))]
        
        self.collection.add(
            documents=documents,
            embeddings=embeddings,
            ids=ids
        )
    
    def search(self, query, n_results=3):
        """Search relevant documents by query"""
        query_embedding = self.embedding_manager.get_embeddings([query]).tolist()
        
        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=n_results
        )
        
        return results