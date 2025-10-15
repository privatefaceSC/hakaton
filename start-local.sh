#!/bin/bash

# Скрипт для локального запуска без Docker

echo "🚀 Локальный запуск AI Presentation Assistant..."

# Проверка Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 не установлен."
    exit 1
fi

# Проверка Ollama
if ! command -v ollama &> /dev/null; then
    echo "❌ Ollama не установлен. Установите с https://ollama.com"
    exit 1
fi

echo "✅ Python и Ollama найдены"

# Запуск Ollama
echo "🤖 Запуск Ollama..."
ollama serve &
OLLAMA_PID=$!

# Ждем запуска Ollama
sleep 3

# Загрузка модели
echo "📥 Проверка модели Phi-3..."
ollama pull phi3

# Установка зависимостей
if [ ! -d "venv" ]; then
    echo "📦 Создание виртуального окружения..."
    python3 -m venv venv
fi

echo "📦 Установка зависимостей..."
source venv/bin/activate
pip install -r requirements.txt

# Создание папок
mkdir -p uploads generated

# Запуск Flask
echo "🌐 Запуск Flask приложения..."
cd backend
python app.py

# Cleanup
trap "kill $OLLAMA_PID" EXIT



