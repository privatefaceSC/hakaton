#!/usr/bin/env python3
"""
Простой тестовый скрипт для проверки работы приложения
"""
import os
import sys

# Добавляем путь к backend
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from app import app

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 Запуск AI Presentation Assistant")
    print("=" * 50)
    print("\n📋 Проверка структуры...")
    
    # Проверка папок
    folders = ['uploads', 'generated', 'frontend', 'frontend/css', 'frontend/js']
    for folder in folders:
        exists = os.path.exists(folder)
        icon = "✅" if exists else "❌"
        print(f"{icon} {folder}")
    
    # Проверка файлов
    files = [
        'frontend/index.html',
        'frontend/css/style.css',
        'frontend/js/app.js'
    ]
    print("\n📄 Проверка файлов...")
    for file in files:
        exists = os.path.exists(file)
        icon = "✅" if exists else "❌"
        print(f"{icon} {file}")
    
    print("\n" + "=" * 50)
    print("🌐 Запуск веб-сервера...")
    print("=" * 50)
    print("\n🔗 Откройте в браузере: http://localhost:5000")
    print("⚠️  Для остановки нажмите Ctrl+C\n")
    
    try:
        app.run(host='0.0.0.0', port=5000, debug=True)
    except KeyboardInterrupt:
        print("\n\n👋 Сервер остановлен")

