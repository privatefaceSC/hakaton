from docx import Document

def parse_docx(filepath):
    """Извлечение текста и таблиц из DOCX"""
    data = {
        'text': '',
        'tables': [],
        'metadata': {},
        'type': 'docx'
    }
    
    try:
        doc = Document(filepath)
        
        # Метаданные
        data['metadata'] = {
            'paragraphs': len(doc.paragraphs),
            'tables_count': len(doc.tables)
        }
        
        # Текст
        for para in doc.paragraphs:
            if para.text.strip():
                data['text'] += para.text + '\n'
        
        # Таблицы
        for table in doc.tables:
            table_data = []
            for row in table.rows:
                row_data = [cell.text.strip() for cell in row.cells]
                table_data.append(row_data)
            data['tables'].append(table_data)
    
    except Exception as e:
        print(f"Ошибка при парсинге DOCX {filepath}: {e}")
    
    return data



