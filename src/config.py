import os
from pathlib import Path
from dotenv import load_dotenv

# Явно указываем путь к .env файлу
project_root = Path(__file__).parent.parent
env_path = project_root / '.env'

print(f"🔄 Загружаем .env из: {env_path}")

# Загружаем с явным указанием пути
load_dotenv(env_path)

class Config:
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    EMBEDDING_MODEL = "sentence-transformers/all-mpnet-base-v2"
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200

    BASE_DIR = Path(__file__).parent.parent
    VECTOR_STORE_PATH = BASE_DIR / "vector_store"
    MODELS_PATH = BASE_DIR / "models"

    def __init__(self):
        # Проверка при создании конфига
        if not self.BOT_TOKEN:
            print(f"❌ КРИТИЧЕСКАЯ ОШИБКА: BOT_TOKEN не найден!")
            print(f"📁 Путь к .env: {env_path}")
            print(f"📁 Файл существует: {env_path.exists()}")
            if env_path.exists():
                with open(env_path, 'r', encoding='utf-8') as f:
                    print(f"📄 Содержимое .env: {f.read()}")
        else:
            print(f"✅ Конфиг загружен! Токен: {self.BOT_TOKEN[:10]}...")