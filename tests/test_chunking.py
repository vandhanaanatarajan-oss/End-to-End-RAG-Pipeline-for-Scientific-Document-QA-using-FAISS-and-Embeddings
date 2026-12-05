from app.utils import chunk_text, clean_text


def words(n, prefix="w"):
    return " ".join(f"{prefix}{i}" for i in range(n))


def test_empty_text_gives_no_chunks():
    assert chunk_text("") == []


def test_short_text_is_a_single_chunk():
    text = words(10)
    assert chunk_text(text, chunk_size=800, overlap=120) == [text]


def test_text_exactly_chunk_size_is_a_single_chunk():
    text = words(800)
    assert chunk_text(text, chunk_size=800, overlap=120) == [text]


def test_overlap_is_shared_between_consecutive_chunks():
    chunks = chunk_text(words(25), chunk_size=10, overlap=3)
    # step = 7: windows start at 0, 7, 14, 21
    assert [c.split()[0] for c in chunks] == ["w0", "w7", "w14", "w21"]
    for prev, nxt in zip(chunks, chunks[1:]):
        assert prev.split()[-3:] == nxt.split()[:3]


def test_every_word_is_covered_and_no_chunk_is_empty():
    text = words(103)
    chunks = chunk_text(text, chunk_size=20, overlap=5)
    assert all(c for c in chunks)
    covered = set(w for c in chunks for w in c.split())
    assert covered == set(text.split())


def test_no_chunk_exceeds_chunk_size():
    chunks = chunk_text(words(500), chunk_size=40, overlap=10)
    assert max(len(c.split()) for c in chunks) <= 40


def test_overlap_not_smaller_than_chunk_size_still_terminates():
    # step is clamped to 1 word, so this is slow-moving but must not loop forever
    chunks = chunk_text(words(15), chunk_size=5, overlap=9)
    assert chunks[0].split()[0] == "w0"
    assert chunks[-1].split()[-1] == "w14"


def test_clean_text_collapses_whitespace_and_nuls():
    assert clean_text("a \x00  b\n\n c\t") == "a b c"
