# -*- coding: utf-8 -*-
from sentence_transformers import SentenceTransformer

class EmbeddingManager:
    def __init__(self, model_name="sentence-transformers/all-mpnet-base-v2"):
        self.model = SentenceTransformer(model_name)
    
    def get_embeddings(self, texts):
        """Create vector embeddings for texts"""
        return self.model.encode(texts)