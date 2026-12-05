"""Pure retrieval helpers.

This module deliberately imports only the standard library so that it can be
used by the evaluation framework and unit tests without loading FAISS,
sentence-transformers or the OpenAI client.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Sequence

# Upper bound on how many chunks a single query may request. Enforced in
# retrieve_chunks(), in the API request schema and when reading the TOP_K
# environment variable, so an oversized request fails fast with a clear error.
MAX_TOP_K = 50


@dataclass
class RetrievalResult:
    score: float
    source: str
    page: int
    chunk_id: int
    text: str


def retrieve_chunks(
    index: Any,
    metadata: Sequence[Dict],
    query_embedding: Any,
    top_k: int,
) -> List[RetrievalResult]:
    """Search ``index`` with an already-computed query embedding.

    ``index`` is any object with a FAISS-style ``search(x, k)`` method returning
    ``(scores, indices)`` arrays of shape ``(1, k)``. ``query_embedding`` must
    have shape ``(1, dim)``. Results are returned best-first. Positions that
    FAISS fills with ``-1`` (fewer than ``top_k`` vectors in the index) are
    skipped.

    Raises:
        ValueError: if ``top_k`` is outside ``1..MAX_TOP_K``, or if the index returns a
            position with no matching metadata entry (index/metadata drift,
            e.g. one was rebuilt without the other).
    """
    if not 1 <= top_k <= MAX_TOP_K:
        raise ValueError(f"top_k must be between 1 and {MAX_TOP_K}, got {top_k}")

    scores, indices = index.search(query_embedding, top_k)
    results: List[RetrievalResult] = []

    for idx, score in zip(indices[0], scores[0]):
        idx = int(idx)
        if idx == -1:
            continue
        if idx >= len(metadata):
            raise ValueError(
                f"Index returned position {idx} but metadata has only "
                f"{len(metadata)} entries. The FAISS index and metadata file are "
                "out of sync; re-run ingestion."
            )
        item = metadata[idx]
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
