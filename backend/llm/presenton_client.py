import requests
import json
import os

PRESENTON_URL = os.getenv('PRESENTON_URL', 'http://localhost:3000')

def generate_presentation_with_presenton(parsed_documents, session_id):
    """
    Генерация презентации через Presenton API
    
    Args:
        parsed_documents: list с распарсенными документами
        session_id: ID сессии для имени файла
    
    Returns:
        tuple: (success: bool, file_path или error_message: str)
    """
    try:
        # Подготовка данных: извлекаем текст из документов
        combined_text = []
        for doc in parsed_documents:
            text = doc.get('text', '')
            if text:
                combined_text.append(text[:2000])  # Первые 2000 символов каждого документа
        
        full_text = '\n\n'.join(combined_text)
        
        # Формируем промпт для Presenton
        prompt = f"""Создай презентацию для инвестиционного совета на основе следующих документов:

{full_text[:5000]}

Презентация должна содержать:
1. Титульный слайд с названием проекта
2. Обзор проекта и его цели
3. Проблематика, которую решает проект
4. Предлагаемое решение
5. Финансовые показатели (если есть в документах)

Сделай презентацию профессиональной и понятной для инвесторов."""

        print("\n" + "="*60)
        print("ГЕНЕРАЦИЯ ПРЕЗЕНТАЦИИ ЧЕРЕЗ PRESENTON API")
        print("="*60)
        print(f"URL: {PRESENTON_URL}/api/v1/ppt/presentation/generate")
        print(f"Длина промпта: {len(prompt)} символов")
        
        # Отправка запроса к Presenton API
        response = requests.post(
            f"{PRESENTON_URL}/api/v1/ppt/presentation/generate",
            json={
                'prompt': prompt,
                'slides_count': 5,  # Ограничение для тестирования
            },
            timeout=300,  # 5 минут на генерацию
            stream=False
        )
        
        print(f"Статус ответа: {response.status_code}")
        
        if response.status_code == 200:
            # Сохраняем полученный файл
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            output_folder = os.path.join(base_dir, 'generated')
            os.makedirs(output_folder, exist_ok=True)
            
            filename = f"presentation_{session_id}.pptx"
            output_path = os.path.join(output_folder, filename)
            
            with open(output_path, 'wb') as f:
                f.write(response.content)
            
            print(f"✓ Презентация сохранена: {output_path}")
            print(f"✓ Размер файла: {len(response.content)} bytes")
            print("="*60 + "\n")
            
            return True, output_path
        else:
            error_msg = f"Ошибка Presenton API: {response.status_code} - {response.text[:200]}"
            print(f"✗ {error_msg}")
            print("="*60 + "\n")
            return False, error_msg
            
    except Exception as e:
        error_msg = f"Ошибка подключения к Presenton: {e}"
        print(f"✗ {error_msg}")
        print("="*60 + "\n")
        return False, error_msg

def check_presenton_health():
    """Проверка доступности Presenton"""
    try:
        response = requests.get(f"{PRESENTON_URL}/", timeout=5)
        return response.status_code == 200
    except:
        return False



