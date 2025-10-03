# Ingestion pipeline for documents
# Stores raw text and vector embeddings, supports incremental updates and large files (basic chunking)

import os
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle

EMBEDDING_MODEL = 'all-MiniLM-L6-v2'
EMBEDDING_DIM = 384
MODEL = SentenceTransformer(EMBEDDING_MODEL)

# Use absolute path for data directory at project root
DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '../data'))
VECTOR_INDEX_PATH = os.path.join(DATA_DIR, 'faiss.index')
DOCS_PATH = os.path.join(DATA_DIR, 'docs.pkl')

os.makedirs(DATA_DIR, exist_ok=True)

def chunk_text(text, max_length=500):
    # Simple chunking by sentences or fixed length
    return [text[i:i+max_length] for i in range(0, len(text), max_length)]

def load_index():
    if os.path.exists(VECTOR_INDEX_PATH):
        return faiss.read_index(VECTOR_INDEX_PATH)
    return faiss.IndexFlatL2(EMBEDDING_DIM)

def load_docs():
    if os.path.exists(DOCS_PATH):
        with open(DOCS_PATH, 'rb') as f:
            return pickle.load(f)
    return []

def save_index(index):
    faiss.write_index(index, VECTOR_INDEX_PATH)

def save_docs(docs):
    with open(DOCS_PATH, 'wb') as f:
        pickle.dump(docs, f)

def ingest_document(doc_id, text):
    """Ingest a document, chunk if large, store raw and vector."""
    index = load_index()
    docs = load_docs()
    chunks = chunk_text(text)
    existing = set((d['doc_id'], d['text']) for d in docs)
    new_chunks = []
    new_embeddings = []
    for chunk in chunks:
        if (doc_id, chunk) not in existing:
            new_chunks.append(chunk)
    if new_chunks:
        embeddings = MODEL.encode(new_chunks)
        index.add(np.array(embeddings, dtype=np.float32))
        for chunk, emb in zip(new_chunks, embeddings):
            docs.append({'doc_id': doc_id, 'text': chunk, 'embedding': emb})
        save_index(index)
        save_docs(docs)
        print(f"Ingested {len(new_chunks)} new chunks for doc {doc_id}")
    else:
        print(f"No new chunks to ingest for doc {doc_id}")

if __name__ == "__main__":
    # sample usage
    doc_id = input("Doc ID: ")
    text = input("Paste document text: ")
    ingest_document(doc_id, text)
