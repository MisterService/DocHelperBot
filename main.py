# -*- coding: utf-8 -*-
from src.bot.bot import TelegramBot
from src.config import Config

def main():
    """Main function to start the bot"""
    print("🚀 Starting Telegram Bot API Helper...")
    
    bot = TelegramBot()
    application = bot.create_application()
    
    print("✅ Bot started and ready!")
    application.run_polling()

if __name__ == "__main__":
    main()