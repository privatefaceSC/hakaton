from pptx import Presentation
from pptx.util import Inches, Pt
from docx import Document
from docx.shared import Pt as DocxPt, RGBColor
from openpyxl import Workbook

def create_pptx(presentation_data, output_path):
    """Создание PPTX презентации"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    for slide_data in presentation_data['slides']:
        if slide_data['type'] == 'title':
            # Титульный слайд
            slide = prs.slides.add_slide(prs.slide_layouts[0])
            title = slide.shapes.title
            subtitle = slide.placeholders[1]
            
            title.text = slide_data['title']
            subtitle.text = f"{slide_data['subtitle']}\n{slide_data['date']}"
        
        elif slide_data['type'] == 'content':
            # Слайд с контентом
            slide = prs.slides.add_slide(prs.slide_layouts[1])
            title = slide.shapes.title
            title.text = slide_data['title']
            
            # Добавляем текстовый блок
            left = Inches(1)
            top = Inches(2)
            width = Inches(8)
            height = Inches(4)
            
            textbox = slide.shapes.add_textbox(left, top, width, height)
            text_frame = textbox.text_frame
            text_frame.word_wrap = True
            
            content = slide_data['content']
            # Разбиваем на параграфы
            paragraphs = content.split('\n')
            for para_text in paragraphs:
                if para_text.strip():
                    p = text_frame.add_paragraph()
                    p.text = para_text.strip()
                    p.level = 0
                    p.font.size = Pt(14)
        
        elif slide_data['type'] == 'table':
            # Слайд с таблицей
            slide = prs.slides.add_slide(prs.slide_layouts[5])
            title = slide.shapes.title
            title.text = slide_data['title']
            
            table_data = slide_data.get('table', [])
            if table_data:
                rows = len(table_data)
                cols = len(table_data[0]) if table_data else 0
                
                left = Inches(1)
                top = Inches(2)
                width = Inches(8)
                height = Inches(4)
                
                if rows > 0 and cols > 0:
                    table = slide.shapes.add_table(rows, cols, left, top, width, height).table
                    
                    for i, row in enumerate(table_data):
                        for j, cell_value in enumerate(row):
                            table.cell(i, j).text = str(cell_value) if cell_value else ''
    
    prs.save(output_path)

def create_docx(presentation_data, output_path):
    """Создание DOCX документа"""
    doc = Document()
    
    # Титульная страница
    title_slide = presentation_data['slides'][0]
    title = doc.add_heading(title_slide['title'], 0)
    title.alignment = 1  # Центрирование
    
    doc.add_paragraph(title_slide.get('subtitle', ''))
    doc.add_paragraph(title_slide.get('date', ''))
    doc.add_page_break()
    
    # Остальные слайды
    for slide_data in presentation_data['slides'][1:]:
        doc.add_heading(slide_data['title'], 1)
        
        if slide_data['type'] == 'content':
            content = slide_data['content']
            paragraphs = content.split('\n')
            for para_text in paragraphs:
                if para_text.strip():
                    doc.add_paragraph(para_text.strip(), style='List Bullet')
        
        elif slide_data['type'] == 'table':
            table_data = slide_data.get('table', [])
            if table_data and len(table_data) > 0:
                rows = len(table_data)
                cols = len(table_data[0])
                table = doc.add_table(rows=rows, cols=cols)
                table.style = 'Light Grid Accent 1'
                
                for i, row in enumerate(table_data):
                    for j, cell_value in enumerate(row):
                        table.cell(i, j).text = str(cell_value) if cell_value else ''
        
        doc.add_paragraph()  # Пустая строка
    
    doc.save(output_path)

def create_xlsx(presentation_data, output_path):
    """Создание XLSX файла с данными презентации"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Презентация"
    
    row = 1
    
    for slide_data in presentation_data['slides']:
        ws.cell(row=row, column=1, value=slide_data['title'])
        ws.cell(row=row, column=1).font = ws.cell(row=row, column=1).font.copy(bold=True, size=14)
        row += 1
        
        if slide_data['type'] == 'content':
            content = slide_data['content']
            ws.cell(row=row, column=1, value=content)
            row += 2
        
        elif slide_data['type'] == 'table':
            table_data = slide_data.get('table', [])
            for table_row in table_data:
                for col, cell_value in enumerate(table_row, 1):
                    ws.cell(row=row, column=col, value=cell_value)
                row += 1
            row += 1
    
    wb.save(output_path)

def create_pdf(presentation_data, output_path):
    """Создание PDF (пока не реализовано, создаем DOCX)"""
    print("\n⚠️ ВНИМАНИЕ: PDF генерация пока не реализована")
    print("   Создается DOCX файл вместо PDF")
    print("   Для конвертации в PDF используйте DOCX или PPTX\n")
    
    # Создаем DOCX файл
    docx_path = output_path.replace('.pdf', '.docx')
    create_docx(presentation_data, docx_path)
    
    # Возвращаем путь к DOCX
    return docx_path



