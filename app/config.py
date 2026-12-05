from __future__ import annotations

import os
from pathlib import Path
from dotenv import load_dotenv

from app.retrieval import MAX_TOP_K

load_dotenv()

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "notes"
STORAGE_DIR = PROJECT_ROOT / "storage"

FAISS_INDEX_PATH = STORAGE_DIR / "faiss_index.bin"
METADATA_PATH = STORAGE_DIR / "metadata.pkl"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
TOP_K = int(os.getenv("TOP_K", "5"))
if not 1 <= TOP_K <= MAX_TOP_K:
    raise ValueError(f"TOP_K must be between 1 and {MAX_TOP_K}, got {TOP_K}")
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "120"))
