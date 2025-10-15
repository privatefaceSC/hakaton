import os
from .pdf_parser import parse_pdf
from .docx_parser import parse_docx
from .xlsx_parser import parse_xlsx
from .pptx_parser import parse_pptx

PARSERS = {
    '.pdf': parse_pdf,
    '.docx': parse_docx,
    '.xlsx': parse_xlsx,
    '.pptx': parse_pptx
}

def parse_all_documents(folder_path):
    """Парсинг всех документов в папке"""
    parsed_documents = []
    
    for filename in os.listdir(folder_path):
        filepath = os.path.join(folder_path, filename)
        if not os.path.isfile(filepath):
            continue
        
        ext = os.path.splitext(filename)[1].lower()
        if ext in PARSERS:
            print(f"Парсинг: {filename}")
            data = PARSERS[ext](filepath)
            data['filename'] = filename
            parsed_documents.append(data)
    
    return parsed_documents



