from __future__ import annotations

from fastapi import FastAPI

from app.rag import DiffusionNotesRAG
from app.schemas import QuestionRequest

app = FastAPI(title="Diffusion Notes RAG API")
rag = DiffusionNotesRAG()


@app.get("/")
def root() -> dict:
    return {"message": "Diffusion Notes RAG API is running."}


@app.post("/ask")
def ask(req: QuestionRequest) -> dict:
    return rag.ask(req.question, top_k=req.top_k)
