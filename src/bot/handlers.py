# -*- coding: utf-8 -*-
from telegram import Update
from telegram.ext import ContextTypes
from src.rag.vector_store import VectorStoreManager

class BotMessageHandler:
    def __init__(self):
        self.vector_store = VectorStoreManager()
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        welcome_text = """
Hello! I am a smart assistant for Telegram Bot API documentation.

Just ask a question about Telegram Bot API, and I will find the most relevant information from the official documentation.

For example, you can ask:
• How to send messages?
• What is Inline Keyboard?
• How to work with webhook?

Ask your question:
        """
        await update.message.reply_text(welcome_text)
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_query = update.message.text
        
        search_results = self.vector_store.search(user_query)
        
        if not search_results['documents']:
            await update.message.reply_text("Sorry, I didn't find relevant information in the documentation.")
            return
        
        context_docs = "\n\n".join(search_results['documents'][0])
        response = self._generate_response(user_query, context_docs)
        
        await update.message.reply_text(response)
    
    def _generate_response(self, query, context):
        return f"""For your query «{query}» I found in the documentation:

{context[:3000]}...

---
*This is information from the official Telegram Bot API documentation.*"""