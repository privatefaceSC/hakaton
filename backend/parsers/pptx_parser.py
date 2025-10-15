from pptx import Presentation

def parse_pptx(filepath):
    """Извлечение текста и таблиц из PPTX"""
    data = {
        'text': '',
        'tables': [],
        'metadata': {},
        'type': 'pptx',
        'slides': []
    }
    
    try:
        prs = Presentation(filepath)
        
        data['metadata'] = {
            'slides_count': len(prs.slides)
        }
        
        for slide_num, slide in enumerate(prs.slides, 1):
            slide_data = {'num': slide_num, 'text': '', 'tables': []}
            
            for shape in slide.shapes:
                # Текст
                if hasattr(shape, "text"):
                    text = shape.text.strip()
                    if text:
                        slide_data['text'] += text + '\n'
                        data['text'] += text + '\n'
                
                # Таблицы
                if shape.has_table:
                    table = shape.table
                    table_data = []
                    for row in table.rows:
                        row_data = [cell.text.strip() for cell in row.cells]
                        table_data.append(row_data)
                    slide_data['tables'].append(table_data)
                    data['tables'].append(table_data)
            
            data['slides'].append(slide_data)
    
    except Exception as e:
        print(f"Ошибка при парсинге PPTX {filepath}: {e}")
    
    return data



