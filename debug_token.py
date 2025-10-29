# -*- coding: utf-8 -*-
import os
from dotenv import load_dotenv
from pathlib import Path

# Получаем абсолютный путь к корневой папке проекта
project_root = Path(__file__).parent
env_file_path = project_root / '.env'

print(f"🔍 Ищем .env файл по пути: {env_file_path}")
print(f"📁 Файл существует: {env_file_path.exists()}")

# Явно загружаем .env по полному пути
load_dotenv(env_file_path)

# Проверяем токен
token = os.getenv("BOT_TOKEN")
print("Токен из .env:", token)
print("Тип токена:", type(token))
print("Длина токена:", len(token) if token else 0)

if token:
    print("✅ Токен успешно загружен!")
    print("Первые 10 символов:", token[:10])
    print("Соответствует формату:", ":" in token and token.split(":")[0].isdigit())
else:
    print("❌ Токен не загружен!")
    
    # Дополнительная диагностика
    print("\n🔧 Дополнительная диагностика:")
    if env_file_path.exists():
        with open(env_file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            print("Содержимое .env файла:")
            print(repr(content))
    else:
        print("Файл .env не найден!")
        print("Содержимое папки проекта:")
        for file in project_root.iterdir():
            print(f"  - {file.name}")# -*- coding: utf-8 -*-
import os
from dotenv import load_dotenv
from pathlib import Path

# Получаем абсолютный путь к корневой папке проекта
project_root = Path(__file__).parent
env_file_path = project_root / '.env'

print(f"🔍 Ищем .env файл по пути: {env_file_path}")
print(f"📁 Файл существует: {env_file_path.exists()}")

# Явно загружаем .env по полному пути
load_dotenv(env_file_path)

# Проверяем токен
token = os.getenv("BOT_TOKEN")
print("Токен из .env:", token)
print("Тип токена:", type(token))
print("Длина токена:", len(token) if token else 0)

if token:
    print("✅ Токен успешно загружен!")
    print("Первые 10 символов:", token[:10])
    print("Соответствует формату:", ":" in token and token.split(":")[0].isdigit())
else:
    print("❌ Токен не загружен!")
    
    # Дополнительная диагностика
    print("\n🔧 Дополнительная диагностика:")
    if env_file_path.exists():
        with open(env_file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            print("Содержимое .env файла:")
            print(repr(content))
    else:
        print("Файл .env не найден!")
        print("Содержимое папки проекта:")
        for file in project_root.iterdir():
            print(f"  - {file.name}")