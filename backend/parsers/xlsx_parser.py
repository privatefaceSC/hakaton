from openpyxl import load_workbook

def parse_xlsx(filepath):
    """Извлечение данных из XLSX"""
    data = {
        'text': '',
        'tables': [],
        'metadata': {},
        'type': 'xlsx',
        'sheets': {}
    }
    
    try:
        wb = load_workbook(filepath, data_only=True)
        
        data['metadata'] = {
            'sheets_count': len(wb.sheetnames),
            'sheets_names': wb.sheetnames
        }
        
        for sheet_name in wb.sheetnames:
            ws = wb[sheet_name]
            sheet_data = []
            
            for row in ws.iter_rows(values_only=True):
                # Пропускаем пустые строки
                if any(cell is not None for cell in row):
                    sheet_data.append(list(row))
            
            data['sheets'][sheet_name] = sheet_data
            data['tables'].append(sheet_data)
            
            # Текстовое представление
            data['text'] += f"\n=== Лист: {sheet_name} ===\n"
            for row in sheet_data:
                data['text'] += '\t'.join(str(cell) if cell else '' for cell in row) + '\n'
    
    except Exception as e:
        print(f"Ошибка при парсинге XLSX {filepath}: {e}")
    
    return data



