from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from rag import DiffusionNotesRAG

app = FastAPI(title="Diffusion Notes RAG API")
rag = DiffusionNotesRAG()


class QuestionRequest(BaseModel):
    question: str
    top_k: int = 5


@app.get("/")
def root() -> dict:
    return {"message": "Diffusion Notes RAG API is running."}


@app.post("/ask")
def ask(req: QuestionRequest) -> dict:
    return rag.ask(req.question, top_k=req.top_k)
