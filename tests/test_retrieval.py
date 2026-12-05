import numpy as np
import pytest

from app.retrieval import MAX_TOP_K, RetrievalResult, retrieve_chunks

faiss = pytest.importorskip("faiss")


def make_index(vectors):
    vectors = np.asarray(vectors, dtype="float32")
    index = faiss.IndexFlatIP(vectors.shape[1])
    index.add(vectors)
    return index


def make_metadata(n):
    return [
        {"source": f"doc{i}.pdf", "page": i + 1, "chunk_id": 0, "text": f"text {i}"}
        for i in range(n)
    ]


UNIT_VECTORS = [[1, 0, 0], [0, 1, 0], [0, 0, 1], [0.6, 0.8, 0]]


def query(vec):
    return np.asarray([vec], dtype="float32")


def test_returns_results_best_first_with_correct_metadata():
    index = make_index(UNIT_VECTORS)
    meta = make_metadata(4)
    results = retrieve_chunks(index, meta, query([0, 1, 0]), top_k=2)

    assert [r.source for r in results] == ["doc1.pdf", "doc3.pdf"]
    assert [r.page for r in results] == [2, 4]
    assert results[0].score == pytest.approx(1.0)
    assert results[1].score == pytest.approx(0.8)
    assert all(isinstance(r, RetrievalResult) for r in results)
    assert results[0].text == "text 1"


def test_top_k_larger_than_index_skips_missing_positions():
    index = make_index(UNIT_VECTORS)
    results = retrieve_chunks(index, make_metadata(4), query([1, 0, 0]), top_k=10)
    assert len(results) == 4
    assert results[0].source == "doc0.pdf"


@pytest.mark.parametrize("bad_k", [0, -1, MAX_TOP_K + 1, 1000])
def test_out_of_range_top_k_raises(bad_k):
    index = make_index(UNIT_VECTORS)
    with pytest.raises(ValueError, match=f"between 1 and {MAX_TOP_K}"):
        retrieve_chunks(index, make_metadata(4), query([1, 0, 0]), top_k=bad_k)


def test_max_top_k_is_50():
    assert MAX_TOP_K == 50


@pytest.mark.parametrize("k", [1, 2, 3, 5, 10, MAX_TOP_K])
def test_in_range_top_k_matches_brute_force_ranking(k):
    """Within 1..MAX_TOP_K the results are exactly the true top-k by inner product."""
    rng = np.random.default_rng(0)
    vectors = rng.normal(size=(120, 16)).astype("float32")
    vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)
    q = rng.normal(size=(1, 16)).astype("float32")
    q /= np.linalg.norm(q)

    expected_order = np.argsort(-(vectors @ q[0]))[:k]
    expected_scores = (vectors @ q[0])[expected_order]

    results = retrieve_chunks(make_index(vectors), make_metadata(120), q, top_k=k)

    assert len(results) == k
    assert [r.page for r in results] == [int(i) + 1 for i in expected_order]
    assert [r.score for r in results] == pytest.approx(expected_scores.tolist(), abs=1e-5)


def test_metadata_shorter_than_index_raises_clear_error():
    index = make_index(UNIT_VECTORS)  # 4 vectors
    with pytest.raises(ValueError, match="out of sync"):
        retrieve_chunks(index, make_metadata(2), query([0, 0, 1]), top_k=1)


def test_retrieve_chunks_works_with_any_search_object():
    class FakeIndex:
        def search(self, x, k):
            return np.array([[0.9, 0.5]]), np.array([[1, 0]])

    results = retrieve_chunks(FakeIndex(), make_metadata(2), query([1, 0, 0]), top_k=2)
    assert [r.page for r in results] == [2, 1]
