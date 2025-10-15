import pdfplumber
# import PyPDF2

def parse_pdf(filepath):
    """Извлечение текста и таблиц из PDF"""
    data = {
        'text': '',
        'tables': [],
        'metadata': {},
        'type': 'pdf'
    }
    
    try:
        # Извлечение текста и таблиц с pdfplumber
        with pdfplumber.open(filepath) as pdf:
            data['metadata'] = {
                'pages': len(pdf.pages),
                'title': pdf.metadata.get('Title', '')
            }
            
            for page in pdf.pages:
                # Текст
                text = page.extract_text()
                if text:
                    data['text'] += text + '\n'
                
                # Таблицы
                tables = page.extract_tables()
                for table in tables:
                    if table:
                        data['tables'].append(table)
    except Exception as e:
        print(f"Ошибка при парсинге PDF {filepath}: {e}")
    
    return data



