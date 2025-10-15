#!/bin/bash

echo "🚀 Запуск AI Presentation Assistant в Docker..."
echo ""

# Проверка Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker не установлен"
    exit 1
fi

# Выбор режима
echo "Выберите режим запуска:"
echo "1) С Presenton (полная версия)"
echo "2) Без Presenton (быстрый запуск)"
echo ""
read -p "Введите номер (1 или 2): " choice

case $choice in
    1)
        echo "📦 Запуск с Presenton..."
        docker compose -f docker-compose.yml up --build -d
        ;;
    2)
        echo "📦 Быстрый запуск без Presenton..."
        docker compose -f docker-compose-simple.yml up --build -d
        ;;
    *)
        echo "❌ Неверный выбор"
        exit 1
        ;;
esac

echo ""
echo "✅ Контейнеры запущены!"
echo ""
echo "🌐 Приложение: http://localhost:5000"
echo "🔍 Проверка статики: http://localhost:5000/health"
echo ""
echo "📝 Просмотр логов:"
echo "   docker compose logs -f app"
echo ""
echo "🛑 Остановка:"
echo "   docker compose down"

