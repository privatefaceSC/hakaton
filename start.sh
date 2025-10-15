#!/bin/bash

# Скрипт запуска AI Presentation Assistant

echo "🚀 Запуск AI Presentation Assistant..."

# Проверка Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker не установлен. Установите Docker и попробуйте снова."
    exit 1
fi

# Проверка Docker Compose
if ! command -v docker compose &> /dev/null; then
    echo "❌ Docker Compose не установлен."
    exit 1
fi

echo "✅ Docker найден"

# Запуск контейнеров
echo "📦 Запуск контейнеров..."
docker compose up -d

echo ""
echo "✨ Сервисы запущены!"
echo ""
echo "🌐 Flask приложение: http://localhost:5000"
echo "🎯 Presenton: http://localhost:3000"
echo "🤖 Ollama: http://localhost:11434"
echo ""
echo "📝 Для просмотра логов: docker compose logs -f"
echo "🛑 Для остановки: docker compose down"



