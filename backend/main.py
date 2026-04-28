from fastapi import FastAPI
from pydantic import BaseModel

from backend.rag_pipeline import rag_query

app = FastAPI()


# Request body
class ChatRequest(BaseModel):
    query: str
    role: str


# Health check
@app.get("/")
def home():
    return {"message": "RAG RBAC API is running 🚀"}


# Chat endpoint
@app.post("/chat")
def chat(request: ChatRequest):
    answer, docs = rag_query(request.query, request.role)

    sources = list(set([doc.metadata.get("source") for doc in docs]))

    return {
        "query": request.query,
        "role": request.role,
        "answer": answer,
        "sources": sources
    }