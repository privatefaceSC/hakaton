from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Загрузка компактной модели для эмбеддингов
model = None

def get_model():
    """Ленивая загрузка модели"""
    global model
    if model is None:
        # Используем легковесную модель
        model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
    return model

def encode_chunks(chunks):
    """Создание эмбеддингов для чанков"""
    model = get_model()
    texts = [chunk['text'] for chunk in chunks]
    embeddings = model.encode(texts, show_progress_bar=True)
    
    for chunk, embedding in zip(chunks, embeddings):
        chunk['embedding'] = embedding
    
    return chunks

def find_relevant_chunks(query, chunks, top_k=5):
    """Поиск наиболее релевантных чанков"""
    if not chunks:
        return []
    
    model = get_model()
    query_embedding = model.encode([query])[0]
    
    # Вычисление косинусного сходства
    chunk_embeddings = np.array([chunk['embedding'] for chunk in chunks])
    similarities = cosine_similarity([query_embedding], chunk_embeddings)[0]
    
    # Сортировка по релевантности
    top_indices = np.argsort(similarities)[-top_k:][::-1]
    
    relevant_chunks = []
    for idx in top_indices:
        chunk = chunks[idx].copy()
        chunk['similarity'] = float(similarities[idx])
        relevant_chunks.append(chunk)
    
    return relevant_chunks



