# -*- coding: utf-8 -*-
from langchain.text_splitter import RecursiveCharacterTextSplitter

class TextProcessor:
    def __init__(self, chunk_size=1000, chunk_overlap=200):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,

        )
    
    def chunk_text(self, text):
        """Split text into chunks for better processing"""
        chunks = self.text_splitter.split_text(text)
        return chunks