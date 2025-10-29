# -*- coding: utf-8 -*-
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from src.bot.handlers import BotMessageHandler
from src.config import Config

class TelegramBot:
    def __init__(self):
        self.config = Config()
        self.message_handler = BotMessageHandler()
    
    def create_application(self):
        application = Application.builder().token(self.config.BOT_TOKEN).build()
        
        application.add_handler(CommandHandler("start", self.message_handler.start_command))
        application.add_handler(MessageHandler(filters=filters.TEXT & ~filters.COMMAND, callback=self.message_handler.handle_message))
        
        return application