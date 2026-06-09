"""Minimal query API. Run: uvicorn src.api:app --port 8000"""

from fastapi import FastAPI
from pydantic import BaseModel

from src.rag import answer

app = FastAPI(title="Meraki RAG")


class Query(BaseModel):
    question: str
    use_reranker: bool | None = None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/query")
def query(q: Query):
    result = answer(q.question, use_reranker=q.use_reranker)
    return {"answer": result["answer"], "sources": result["sources"]}
