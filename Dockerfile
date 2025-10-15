FROM python:3.11-slim

WORKDIR /app

# Установка системных зависимостей
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Установка Ollama
RUN curl -fsSL https://ollama.com/install.sh | sh

# Копирование файлов приложения
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./backend/
COPY frontend/ ./frontend/

# Создание папок для загрузок
RUN mkdir -p uploads generated

# Переменные окружения
ENV FLASK_APP=backend/app.py
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

EXPOSE 5000
EXPOSE 11434

# Запуск Ollama и Flask
CMD ollama serve & sleep 5 && ollama pull phi3 && python backend/app.py



