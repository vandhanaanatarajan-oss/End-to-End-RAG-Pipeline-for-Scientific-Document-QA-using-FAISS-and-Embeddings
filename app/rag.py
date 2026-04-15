from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

import faiss
import numpy as np
from openai import OpenAI
from sentence_transformers import SentenceTransformer

from app.config import EMBEDDING_MODEL, FAISS_INDEX_PATH, METADATA_PATH, OPENAI_API_KEY, OPENAI_MODEL, TOP_K
from app.utils import load_pickle


@dataclass
class RetrievalResult:
    score: float
    source: str
    page: int
    chunk_id: int
    text: str


class DiffusionNotesRAG:
    def __init__(self) -> None:
        self.index = faiss.read_index(str(FAISS_INDEX_PATH))
        self.metadata: List[Dict] = load_pickle(METADATA_PATH)
        self.embedder = SentenceTransformer(EMBEDDING_MODEL)

    def retrieve(self, question: str, top_k: int = TOP_K) -> List[RetrievalResult]:
        question_embedding = self.embedder.encode(
            [question], convert_to_numpy=True, normalize_embeddings=True
        ).astype("float32")

        scores, indices = self.index.search(question_embedding, top_k)
        results: List[RetrievalResult] = []

        for idx, score in zip(indices[0], scores[0]):
            if idx == -1:
                continue
            item = self.metadata[idx]
            results.append(
                RetrievalResult(
                    score=float(score),
                    source=item["source"],
                    page=int(item["page"]),
                    chunk_id=int(item["chunk_id"]),
                    text=item["text"],
                )
            )

        return results

    def build_prompt(self, question: str, chunks: List[RetrievalResult]) -> str:
        context = "\n\n".join(
            [
                f"[Source: {c.source}, page {c.page}, chunk {c.chunk_id}]\n{c.text}"
                for c in chunks
            ]
        )

        return f"""
You are a teaching assistant answering questions about diffusion models.
Use only the provided context from the lecture notes and papers.
If the answer is not present, say that the notes do not clearly cover it.
When you answer, cite sources inline in this exact style: [source, p.X].

Context:
{context}

Question:
{question}

Answer:
""".strip()

    def generate(self, prompt: str) -> str:
        if not OPENAI_API_KEY:
            return (
                "OPENAI_API_KEY is not set. Retrieval worked successfully, so review the retrieved chunks below "
                "or add an API key to enable generated answers."
            )

        client = OpenAI(api_key=OPENAI_API_KEY)
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            temperature=0.2,
            messages=[
                {"role": "system", "content": "Answer only from the supplied notes."},
                {"role": "user", "content": prompt},
            ],
        )
        return response.choices[0].message.content or "No answer generated."

    def ask(self, question: str, top_k: int = TOP_K) -> Dict:
        retrieved = self.retrieve(question, top_k=top_k)
        prompt = self.build_prompt(question, retrieved)
        answer = self.generate(prompt)
        return {
            "question": question,
            "answer": answer,
            "sources": [r.__dict__ for r in retrieved],
        }
