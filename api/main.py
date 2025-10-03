# FastAPI app for document ingestion, semantic search, Q&A, and completeness check
from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel
from typing import List
import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../ingestion')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../search')))
from pipeline import ingest_document
from semantic_search import semantic_search

app = FastAPI()

class IngestRequest(BaseModel):
    doc_id: str
    text: str

class SearchRequest(BaseModel):
    query: str
    top_k: int = 5

@app.post("/ingest")
def ingest(req: IngestRequest):
    ingest_document(req.doc_id, req.text)
    return {"status": "success"}

@app.post("/search")
def search(req: SearchRequest):
    results = semantic_search(req.query, req.top_k)
    for r in results:
        if "embedding" in r:
            r.pop("embedding")
    return {"results": results}

@app.post("/completeness-check")
def completeness_check(req: SearchRequest):
    # For v1, just return top_k relevant chunks as 'coverage'
    results = semantic_search(req.query, req.top_k)
    for r in results:
        if "embedding" in r:
            r.pop("embedding")
    return {"coverage": results}

@app.post("/qa")
def qa(req: SearchRequest):
    # For v1, return top result as answer
    results = semantic_search(req.query, 1)
    for r in results:
        if "embedding" in r:
            r.pop("embedding")
    return {"answer": results[0]["text"] if results else "No answer found."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
