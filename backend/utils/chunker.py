import re

def split_into_chunks(text, chunk_size=500, overlap=50):
    """Разбиение текста на чанки с перекрытием"""
    if not text or len(text.strip()) == 0:
        return []
    
    # Разбиваем на предложения
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    chunks = []
    current_chunk = []
    current_size = 0
    
    for sentence in sentences:
        sentence_len = len(sentence)
        
        if current_size + sentence_len > chunk_size and current_chunk:
            # Сохраняем текущий чанк
            chunks.append(' '.join(current_chunk))
            
            # Начинаем новый с перекрытием
            overlap_text = ' '.join(current_chunk[-2:]) if len(current_chunk) > 2 else ''
            current_chunk = [overlap_text, sentence] if overlap_text else [sentence]
            current_size = len(overlap_text) + sentence_len
        else:
            current_chunk.append(sentence)
            current_size += sentence_len
    
    # Добавляем последний чанк
    if current_chunk:
        chunks.append(' '.join(current_chunk))
    
    return chunks

def prepare_chunks_from_documents(parsed_documents):
    """Подготовка чанков из всех документов с метаданными"""
    all_chunks = []
    
    for doc in parsed_documents:
        text = doc.get('text', '')
        filename = doc.get('filename', 'unknown')
        doc_type = doc.get('type', 'unknown')
        
        chunks = split_into_chunks(text)
        
        for i, chunk in enumerate(chunks):
            all_chunks.append({
                'text': chunk,
                'source': filename,
                'doc_type': doc_type,
                'chunk_id': f"{filename}_{i}",
                'metadata': doc.get('metadata', {})
            })
    
    return all_chunks



