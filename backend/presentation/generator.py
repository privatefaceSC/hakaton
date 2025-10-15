import os
from datetime import datetime
from .output_formats import create_pptx, create_docx, create_pdf, create_xlsx

SECTIONS = [
    {'name': 'Обзор проекта', 'description': 'Краткое описание проекта и его цели'},
    {'name': 'Проблематика', 'description': 'Какую проблему решает проект'},
    {'name': 'Решение', 'description': 'Предлагаемое решение'},
    # Временно отключено для тестирования:
    # {'name': 'Целевая аудитория', 'description': 'Кто будет использовать продукт'},
    # {'name': 'Финансовые показатели', 'description': 'ФЭМ, бюджет, ROI'},
    # {'name': 'Команда', 'description': 'Состав команды и роли'},
    # {'name': 'Дорожная карта', 'description': 'Этапы реализации и сроки'},
]

def generate_presentation(analysis, session_id, output_format='pptx'):
    """Генерация презентации на основе анализа"""
    from llm.ollama_client import generate_slide_content
    
    # Структура презентации
    presentation_data = {
        'title': analysis.get('project_title', 'Презентация проекта'),
        'date': datetime.now().strftime('%d.%m.%Y'),
        'slides': []
    }
    
    chunks = analysis.get('chunks', [])
    
    # Титульный слайд
    presentation_data['slides'].append({
        'type': 'title',
        'title': presentation_data['title'],
        'subtitle': 'Презентация для инвестиционного совета',
        'date': presentation_data['date']
    })
    
    # Слайд с резюме
    presentation_data['slides'].append({
        'type': 'content',
        'title': 'Резюме проекта',
        'content': analysis.get('summary', '')
    })
    
    # Генерация слайдов для каждого раздела
    for i, section in enumerate(SECTIONS, 1):
        print(f"\n{'='*60}")
        print(f"Генерация слайда {i}/{len(SECTIONS)}: {section['name']}")
        print(f"{'='*60}")
        
        content = generate_slide_content(
            section['name'],
            section['description'],
            chunks
        )
        
        presentation_data['slides'].append({
            'type': 'content',
            'title': section['name'],
            'content': content
        })
        print(f"✓ Слайд '{section['name']}' готов\n")
    
    # Финансовые данные (таблицы)
    if analysis.get('financial_data'):
        presentation_data['slides'].append({
            'type': 'table',
            'title': 'Финансовые показатели',
            'table': analysis['financial_data'][0] if analysis['financial_data'] else []
        })
    
    # Создание выходного файла
    # Находим корневую директорию проекта
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    output_folder = os.path.join(base_dir, 'generated')
    os.makedirs(output_folder, exist_ok=True)
    
    filename = f"presentation_{session_id}.{output_format}"
    output_path = os.path.join(output_folder, filename)
    
    # Генерация презентации в выбранном формате
    print(f"\n{'='*60}")
    print(f"СОЗДАНИЕ ФАЙЛА ПРЕЗЕНТАЦИИ")
    print(f"{'='*60}")
    print(f"Формат: {output_format}")
    print(f"Путь: {output_path}")
    
    if output_format == 'pptx':
        create_pptx(presentation_data, output_path)
    elif output_format == 'docx':
        create_docx(presentation_data, output_path)
    elif output_format == 'pdf':
        create_pdf(presentation_data, output_path)
    elif output_format == 'xlsx':
        create_xlsx(presentation_data, output_path)
    
    print(f"✓ Файл создан успешно")
    print(f"{'='*60}\n")
    
    return output_path

