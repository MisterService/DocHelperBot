# -*- coding: utf-8 -*-
from src.data.scraper import APIDocsScraper
from src.rag.text_processor import TextProcessor
from src.rag.vector_store import VectorStoreManager

def setup_database():
    """Initialize vector database"""
    print("🔄 Starting documentation collection...")
    
    scraper = APIDocsScraper()
    documentation = scraper.scrape_documentation()
    
    print("✅ Documentation collected, processing text...")
    
    processor = TextProcessor()
    chunks = processor.chunk_text(documentation)
    
    print(f"✅ Text processed, created {len(chunks)} chunks")
    print("🔨 Adding to vector database...")
    
    vector_store = VectorStoreManager()
    vector_store.add_documents(chunks)
    
    print("✅ Vector database ready!")

if __name__ == "__main__":
    setup_database()