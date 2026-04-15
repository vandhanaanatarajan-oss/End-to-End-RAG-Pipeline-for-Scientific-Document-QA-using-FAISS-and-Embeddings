from __future__ import annotations

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from app.config import (
    CHUNK_OVERLAP,
    CHUNK_SIZE,
    DATA_DIR,
    EMBEDDING_MODEL,
    FAISS_INDEX_PATH,
    METADATA_PATH,
    STORAGE_DIR,
)
from app.utils import chunk_text, load_pdf_pages, save_pickle


def build_index() -> None:
    STORAGE_DIR.mkdir(parents=True, exist_ok=True)

    all_chunks = []
    metadata = []

    pdf_files = sorted(DATA_DIR.glob("*.pdf"))
    if not pdf_files:
        raise FileNotFoundError(f"No PDF files found in {DATA_DIR}")

    for pdf_path in pdf_files:
        pages = load_pdf_pages(pdf_path)
        for page in pages:
            page_chunks = chunk_text(
                page["text"], chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP
            )
            for chunk_id, chunk in enumerate(page_chunks):
                all_chunks.append(chunk)
                metadata.append(
                    {
                        "source": page["source"],
                        "page": page["page"],
                        "chunk_id": chunk_id,
                        "text": chunk,
                    }
                )

    if not all_chunks:
        raise ValueError("No text chunks were created from the PDFs.")

    model = SentenceTransformer(EMBEDDING_MODEL)
    embeddings = model.encode(
        all_chunks,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True,
    ).astype("float32")

    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)

    faiss.write_index(index, str(FAISS_INDEX_PATH))
    save_pickle(metadata, METADATA_PATH)

    print(f"Indexed {len(all_chunks)} chunks from {len(pdf_files)} PDFs.")
    print(f"Saved index to {FAISS_INDEX_PATH}")
    print(f"Saved metadata to {METADATA_PATH}")


if __name__ == "__main__":
    build_index()
