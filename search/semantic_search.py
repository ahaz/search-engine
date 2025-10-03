# Semantic search service
# Loads embeddings and performs vector similarity search

import os
import faiss
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer


EMBEDDING_MODEL = 'all-MiniLM-L6-v2'
EMBEDDING_DIM = 384
MODEL = SentenceTransformer(EMBEDDING_MODEL)

# Use absolute path for data directory at project root
DATA_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '../data'))
VECTOR_INDEX_PATH = os.path.join(DATA_DIR, 'faiss.index')
DOCS_PATH = os.path.join(DATA_DIR, 'docs.pkl')


def load_index():
    return faiss.read_index(VECTOR_INDEX_PATH)

def load_docs():
    with open(DOCS_PATH, 'rb') as f:
        return pickle.load(f)

def semantic_search(query, top_k=5):
    index = load_index()
    docs = load_docs()
    query_emb = MODEL.encode([query]).astype(np.float32)
    D, I = index.search(query_emb, top_k)
    results = [docs[i] for i in I[0]]
    return results

if __name__ == "__main__":
    query = input("Search query: ")
    results = semantic_search(query)
    for r in results:
        print(f"DocID: {r['doc_id']} | Text: {r['text'][:100]}")
