@echo off
REM Скрипт для локального запуска на Windows

echo 🚀 Локальный запуск AI Presentation Assistant...

REM Проверка Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python не установлен
    exit /b 1
)

REM Проверка Ollama
ollama --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Ollama не установлен. Установите с https://ollama.com
    exit /b 1
)

echo ✅ Python и Ollama найдены

REM Запуск Ollama в фоне
echo 🤖 Запуск Ollama...
start /B ollama serve

REM Ждем запуска
timeout /t 3 /nobreak >nul

REM Загрузка модели
echo 📥 Проверка модели Phi-3...
ollama pull phi3

REM Создание виртуального окружения
if not exist "venv" (
    echo 📦 Создание виртуального окружения...
    python -m venv venv
)

REM Активация venv и установка зависимостей
echo 📦 Установка зависимостей...
call venv\Scripts\activate.bat
pip install -r requirements.txt

REM Создание папок
if not exist "uploads" mkdir uploads
if not exist "generated" mkdir generated

REM Запуск Flask
echo 🌐 Запуск Flask приложения...
cd backend
python app.py



