# AI Presentation Assistant

Автоматическая генерация презентаций для инвестиционного совета на основе анализа документов с использованием локальных LLM моделей.

## Возможности

- 📄 Парсинг документов: PDF, DOCX, XLSX, PPTX
- 🤖 Анализ через локальные AI модели (Phi-3, Qwen2.5)
- 🎯 Автоматическое извлечение ключевой информации
- 📊 Генерация презентаций в форматах: PPTX, DOCX, XLSX, PDF
- ⚡ Интеграция с [Presenton](https://github.com/presenton/presenton) для профессиональных презентаций
- 💬 Интерактивный диалог для уточнений
- 🎨 Современный веб-интерфейс

## Требования

- Python 3.9+
- 32GB RAM (рекомендуется)
- NVIDIA GPU с 4GB+ VRAM (опционально, для ускорения)
- Ollama

## Установка Docker в WSL (Windows)

### 1. Установка WSL2 (если еще не установлен)

В PowerShell (от имени администратора):
```powershell
wsl --install
wsl --set-default-version 2
```

### 2. Установка Docker в WSL

В терминале WSL:
```bash
# Обновление системы
sudo apt-get update && sudo apt-get upgrade -y

# Установка зависимостей
sudo apt-get install -y ca-certificates curl gnupg lsb-release

# Добавление репозитория Docker
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Установка Docker
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# Добавление пользователя в группу docker
sudo usermod -aG docker $USER

# Запуск Docker
sudo service docker start
```

Перезапустите WSL:
```powershell
# В PowerShell
wsl --shutdown
```

## Запуск с Docker (Рекомендуется)

### Автоматический запуск:

**Windows:**
```bash
start-docker.bat
```

**Linux/WSL:**
```bash
chmod +x start-docker.sh
./start-docker.sh
```

### Ручной запуск:

**Вариант 1: С Presenton (полная версия)**
```bash
docker compose -f docker-compose.yml up --build -d
```

**Вариант 2: Без Presenton (быстрый запуск)**
```bash
docker compose -f docker-compose-simple.yml up --build -d
```

### Проверка статики:
После запуска откройте: http://localhost:5000/health

Должен вернуться JSON с информацией о статических файлах.

### Доступ:
- **Flask приложение**: http://localhost:5000
- **Presenton**: http://localhost:3000 (только в полной версии)
- **Ollama**: http://localhost:11434

### Вариант 2: Без Docker (локально)

#### Windows:
```bash
start-local.bat
```

#### Linux/WSL:
```bash
chmod +x start-local.sh
./start-local.sh
```

## Установка без Docker

### 1. Установка Ollama

**Linux/macOS:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**Windows:**
Скачайте установщик с [ollama.com](https://ollama.com/download)

### 2. Загрузка модели

```bash
ollama pull phi3
```

### 3. Установка зависимостей Python

```bash
pip install -r requirements.txt
```

### 4. Запуск

```bash
cd backend
python app.py
```

Откройте браузер: http://localhost:5000

## Использование

1. **Загрузите документы** - перетащите файлы (PDF, DOCX, XLSX, PPTX) в область загрузки
2. **Выберите формат** выходного файла (PPTX, DOCX, XLSX, PDF)
3. **Создайте презентацию** - нажмите кнопку "Создать презентацию"
4. **Скачайте результат** - после обработки скачайте готовую презентацию

## Структура проекта

```
hakaton/
├── backend/
│   ├── app.py                    # Flask приложение
│   ├── parsers/                  # Парсеры документов
│   │   ├── pdf_parser.py
│   │   ├── docx_parser.py
│   │   ├── xlsx_parser.py
│   │   └── pptx_parser.py
│   ├── llm/                      # LLM интеграция
│   │   ├── ollama_client.py
│   │   └── prompts.py
│   ├── presentation/             # Генерация презентаций
│   │   ├── generator.py
│   │   └── output_formats.py
│   └── utils/                    # Утилиты
│       ├── chunker.py
│       └── embeddings.py
├── frontend/                     # Web интерфейс
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
├── uploads/                      # Загруженные файлы
├── generated/                    # Сгенерированные презентации
├── requirements.txt
└── README.md
```

## API Endpoints

### POST /api/upload
Загрузка документов
```json
FormData: files[]
Response: {"session_id": "uuid", "files": [...]}
```

### POST /api/process
Обработка и генерация презентации
```json
Request: {"session_id": "uuid", "format": "pptx"}
Response: {"success": true, "file_id": "filename.pptx"}
```

### GET /api/download/<file_id>
Скачивание сгенерированной презентации

### POST /api/chat
Диалог с ассистентом
```json
Request: {"session_id": "uuid", "message": "текст"}
Response: {"response": "ответ"}
```

## Оптимизация для вашей системы

При 32GB RAM и GTX 1050 Ti (4GB VRAM):

- **Модель**: Phi-3-mini (3.8B) или Qwen2.5:3b - оптимальны для 4GB VRAM
- **Квантизация**: Q4 модели (~2-3GB VRAM)
- **Fallback**: При нехватке VRAM модель автоматически использует CPU

## Технологии

- **Backend**: Flask (MIT)
- **Парсинг**: PyPDF2, python-docx, openpyxl, python-pptx
- **LLM**: Ollama + Phi-3/Qwen2.5
- **Эмбеддинги**: sentence-transformers
- **Frontend**: HTML/CSS/Vanilla JS

Все технологии с открытыми лицензиями (MIT, Apache 2.0, BSD).

## Управление Docker

```bash
# Запуск всех сервисов
docker compose up -d

# Просмотр логов
docker compose logs -f

# Просмотр логов конкретного сервиса
docker compose logs -f app
docker compose logs -f presenton

# Остановка
docker compose down

# Остановка с удалением данных
docker compose down -v

# Перезапуск
docker compose restart
```

## Лицензия

MIT License

## Авторы

Хакатон 2024

