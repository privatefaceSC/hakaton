import requests
from .prompts import *

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3:latest"  # или qwen2.5:3b

def query_ollama(prompt, model=MODEL):
    """Запрос к Ollama"""
    import time
    start_time = time.time()
    try:
        print(f"[Ollama] Отправка запроса к модели {model}...")
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": model,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "num_predict": 1000
                }
            },
            timeout=300  # Увеличили timeout до 5 минут для CPU
        )
        
        elapsed = time.time() - start_time
        if response.status_code == 200:
            result = response.json()['response']
            print(f"[Ollama] ✓ Ответ получен за {elapsed:.1f}с")
            print(f"[Ollama] 📝 Длина ответа: {len(result)} символов")
            print(f"[Ollama] 📄 Содержимое:")
            print("-" * 60)
            print(result[:500] if len(result) > 500 else result)  # Первые 500 символов
            if len(result) > 500:
                print(f"... (остальные {len(result) - 500} символов)")
            print("-" * 60)
            return result
        else:
            print(f"[Ollama] ✗ Ошибка: {response.status_code}")
            return f"Ошибка: {response.status_code}"
    except Exception as e:
        elapsed = time.time() - start_time
        print(f"[Ollama] ✗ Ошибка подключения после {elapsed:.1f}с: {e}")
        return f"Ошибка подключения к Ollama: {e}"

def analyze_documents(parsed_documents):
    """Анализ документов через LLM"""
    from utils.chunker import prepare_chunks_from_documents
    from utils.embeddings import encode_chunks, find_relevant_chunks
    
    print("\n" + "="*60)
    print("НАЧАЛО АНАЛИЗА ДОКУМЕНТОВ")
    print("="*60)
    
    # Подготовка чанков
    print("[1/5] Подготовка чанков...")
    chunks = prepare_chunks_from_documents(parsed_documents)
    chunks = encode_chunks(chunks)
    print(f"✓ Создано {len(chunks)} чанков")
    
    # Извлечение основной информации
    all_text = '\n'.join([doc.get('text', '')[:1000] for doc in parsed_documents])
    
    analysis = {
        'chunks': chunks,
        'summary': '',
        'project_title': '',
        'key_points': [],
        'financial_data': [],
        'goals': []
    }
    
    # Анализ тематики проекта
    print("\n[2/5] Анализ тематики проекта...")
    project_info_prompt = get_project_analysis_prompt(all_text[:3000])
    project_analysis = query_ollama(project_info_prompt)
    analysis['summary'] = project_analysis
    
    # Извлечение названия проекта
    print("\n[3/5] Извлечение названия проекта...")
    title_prompt = get_title_extraction_prompt(all_text[:2000])
    analysis['project_title'] = query_ollama(title_prompt).strip()
    print(f"✓ Название: {analysis['project_title']}")
    
    # Извлечение ключевых пунктов
    print("\n[4/5] Извлечение ключевых пунктов...")
    key_points_prompt = get_key_points_prompt(all_text[:3000])
    key_points_text = query_ollama(key_points_prompt)
    analysis['key_points'] = [p.strip() for p in key_points_text.split('\n') if p.strip()]
    print(f"✓ Найдено {len(analysis['key_points'])} ключевых пунктов")
    
    # Поиск финансовых данных в таблицах
    print("\n[5/5] Поиск финансовых данных...")
    for doc in parsed_documents:
        if doc.get('tables'):
            analysis['financial_data'].extend(doc['tables'][:3])  # Первые 3 таблицы
    print(f"✓ Найдено {len(analysis['financial_data'])} таблиц")
    
    print("\n" + "="*60)
    print("АНАЛИЗ ДОКУМЕНТОВ ЗАВЕРШЕН")
    print("="*60 + "\n")
    
    return analysis

def chat_with_user(session_id, message):
    """Диалог с пользователем"""
    prompt = get_chat_prompt(message)
    return query_ollama(prompt)

def generate_slide_content(section_name, context, chunks):
    """Генерация контента для слайда"""
    from utils.embeddings import find_relevant_chunks
    
    # Поиск релевантной информации
    print(f"  → Поиск релевантной информации для '{section_name}'...")
    relevant = find_relevant_chunks(section_name, chunks, top_k=3)
    relevant_text = '\n'.join([c['text'][:300] for c in relevant])
    print(f"  → Найдено {len(relevant)} релевантных чанков")
    
    print(f"  → Генерация контента через Ollama...")
    prompt = get_slide_content_prompt(section_name, context, relevant_text)
    content = query_ollama(prompt)
    
    # Проверяем, не является ли контент ошибкой
    if "Ошибка" in content:
        print(f"  ⚠ ВНИМАНИЕ: Получена ошибка вместо контента!")
    
    return content



