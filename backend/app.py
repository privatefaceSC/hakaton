from flask import Flask, request, jsonify, send_file, render_template
from werkzeug.utils import secure_filename
import os
import uuid

# Определяем базовую директорию проекта
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FRONTEND_DIR = os.path.join(BASE_DIR, 'frontend')

app = Flask(__name__, 
            template_folder=FRONTEND_DIR, 
            static_folder=FRONTEND_DIR,
            static_url_path='')
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB
app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'uploads')
app.config['GENERATED_FOLDER'] = os.path.join(BASE_DIR, 'generated')

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['GENERATED_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'pdf', 'docx', 'xlsx', 'pptx'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/upload', methods=['POST'])
def upload_files():
    """Загрузка документов"""
    if 'files' not in request.files:
        return jsonify({'error': 'Файлы не найдены'}), 400
    
    files = request.files.getlist('files')
    session_id = str(uuid.uuid4())
    session_folder = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
    os.makedirs(session_folder, exist_ok=True)
    
    uploaded_files = []
    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(session_folder, filename)
            file.save(filepath)
            uploaded_files.append({'name': filename, 'path': filepath})
    
    return jsonify({
        'session_id': session_id,
        'files': uploaded_files,
        'message': f'Загружено файлов: {len(uploaded_files)}'
    })

@app.route('/api/process', methods=['POST'])
def process_documents():
    """Обработка документов и генерация презентации"""
    data = request.json
    session_id = data.get('session_id')
    
    if not session_id:
        return jsonify({'error': 'session_id не указан'}), 400
    
    session_folder = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
    if not os.path.exists(session_folder):
        return jsonify({'error': 'Сессия не найдена'}), 404
    
    try:
        # Добавляем путь к backend в sys.path
        import sys
        backend_path = os.path.dirname(os.path.abspath(__file__))
        if backend_path not in sys.path:
            sys.path.insert(0, backend_path)
        
        # Импортируем модули для обработки
        from parsers.document_parser import parse_all_documents
        from llm.ollama_client import analyze_documents
        from presentation.generator import generate_presentation
        
        print("\n🚀 Начало обработки документов...")
        
        # Парсинг документов
        parsed_data = parse_all_documents(session_folder)
        print(f"✓ Распарсено документов: {len(parsed_data)}")
        
        # Анализ через Ollama LLM
        analysis = analyze_documents(parsed_data)
        
        # Генерация презентации
        output_format = data.get('format', 'pptx')
        output_file = generate_presentation(analysis, session_id, output_format)
        
        print(f"\n✅ Презентация успешно создана: {os.path.basename(output_file)}\n")
        
        return jsonify({
            'success': True,
            'file_id': os.path.basename(output_file),
            'message': 'Презентация успешно создана'
        })
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"❌ Ошибка обработки: {error_details}")
        return jsonify({'error': str(e), 'details': error_details}), 500

@app.route('/api/download/<file_id>')
def download_file(file_id):
    """Скачивание сгенерированной презентации"""
    file_path = os.path.join(app.config['GENERATED_FOLDER'], file_id)
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    return jsonify({'error': 'Файл не найден'}), 404

@app.route('/api/chat', methods=['POST'])
def chat():
    """Диалог с пользователем для уточнений"""
    data = request.json
    session_id = data.get('session_id')
    message = data.get('message')
    
    # Добавляем путь к backend в sys.path
    import sys
    backend_path = os.path.dirname(os.path.abspath(__file__))
    if backend_path not in sys.path:
        sys.path.insert(0, backend_path)
    
    from llm.ollama_client import chat_with_user
    response = chat_with_user(session_id, message)
    
    return jsonify({'response': response})

@app.route('/health')
def health():
    """Проверка здоровья приложения"""
    return jsonify({
        'status': 'ok',
        'frontend_dir': FRONTEND_DIR,
        'frontend_exists': os.path.exists(FRONTEND_DIR),
        'static_files': {
            'index.html': os.path.exists(os.path.join(FRONTEND_DIR, 'index.html')),
            'style.css': os.path.exists(os.path.join(FRONTEND_DIR, 'css', 'style.css')),
            'app.js': os.path.exists(os.path.join(FRONTEND_DIR, 'js', 'app.js'))
        }
    })

if __name__ == '__main__':
    print("=" * 50)
    print("🚀 AI Presentation Assistant")
    print("=" * 50)
    print(f"📁 Base directory: {BASE_DIR}")
    print(f"📁 Frontend directory: {FRONTEND_DIR}")
    print(f"📁 Upload folder: {app.config['UPLOAD_FOLDER']}")
    print(f"📁 Generated folder: {app.config['GENERATED_FOLDER']}")
    print(f"✅ Frontend exists: {os.path.exists(FRONTEND_DIR)}")
    print("=" * 50)
    app.run(host='0.0.0.0', port=5000, debug=True)
