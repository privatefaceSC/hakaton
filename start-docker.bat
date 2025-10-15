@echo off
echo 🚀 Запуск AI Presentation Assistant в Docker...
echo.

REM Проверка Docker
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker не установлен
    exit /b 1
)

echo Выберите режим запуска:
echo 1) С Presenton (полная версия)
echo 2) Без Presenton (быстрый запуск)
echo.
set /p choice="Введите номер (1 или 2): "

if "%choice%"=="1" (
    echo 📦 Запуск с Presenton...
    docker compose -f docker-compose.yml up --build -d
) else if "%choice%"=="2" (
    echo 📦 Быстрый запуск без Presenton...
    docker compose -f docker-compose-simple.yml up --build -d
) else (
    echo ❌ Неверный выбор
    exit /b 1
)

echo.
echo ✅ Контейнеры запущены!
echo.
echo 🌐 Приложение: http://localhost:5000
echo 🔍 Проверка статики: http://localhost:5000/health
echo.
echo 📝 Просмотр логов:
echo    docker compose logs -f app
echo.
echo 🛑 Остановка:
echo    docker compose down

