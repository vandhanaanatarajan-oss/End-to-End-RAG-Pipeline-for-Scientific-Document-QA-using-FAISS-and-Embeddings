import copy
from pathlib import Path

import pytest

from evaluation.gold import (
    GOLD_PATH,
    check_quotes,
    load_gold,
    load_page_texts,
    normalise_ws,
    quote_in_page,
    summary_markdown,
    validate_record,
    validate_records,
)

REPO = Path(__file__).resolve().parent.parent
SHEET = REPO / "evaluation" / "gold" / "REVIEW_SHEET.md"


def good():
    return {
        "id": "q001",
        "question": "What is X?",
        "question_type": "definition",
        "origin": "drafted_from_documents",
        "expected_answerable": True,
        "relevant": [
            {"source": "a.pdf", "page": 3, "quote": "X is Y", "support": "direct"}
        ],
        "needs_visual_verification": False,
        "visual_verification_reason": None,
        "visual_check_pages": [],
        "reviewer_check_additional_pages": [],
        "labeling_notes": "",
        "status": "draft",
        "verified_by": None,
        "verified_on": None,
    }


def mutated(**changes):
    rec = copy.deepcopy(good())
    rec.update(changes)
    return rec


# ----------------------------------------------------------- quote matching
def test_normalise_ws():
    assert normalise_ws("  a \n\t b  ") == "a b"


def test_quote_in_page_ignores_whitespace_but_not_words():
    assert quote_in_page("big  dog", "a big\ndog ran")
    assert not quote_in_page("big cat", "a big dog ran")
    assert not quote_in_page("", "anything")


# ------------------------------------------------------------ schema checks
def test_good_record_is_valid():
    assert validate_record(good()) == []


@pytest.mark.parametrize(
    "rec, fragment",
    [
        (mutated(id="1"), "id must look like"),
        (mutated(question="  "), "empty question"),
        (mutated(question_type="essay"), "bad question_type"),
        (mutated(origin="somewhere"), "bad origin"),
        (mutated(status="approved"), "bad status"),
        (mutated(relevant=[]), "no relevant pages"),
        (mutated(relevant=[{"source": "a.pdf", "page": 0, "quote": "q", "support": "direct"}]), "page must be"),
        (mutated(relevant=[{"source": "a.pdf", "page": 1, "quote": "", "support": "direct"}]), "empty quote"),
        (mutated(relevant=[{"source": "a.pdf", "page": 1, "quote": "q", "support": "maybe"}]), "bad support"),
        (mutated(relevant=[{"source": "a.pdf", "page": 1, "quote": "x" * 601, "support": "direct"}]), "longer than"),
        (mutated(relevant=[{"source": "a.pdf", "page": 1, "quote": "q", "support": "partial"}]), "'direct'"),
        (mutated(question_type="not-covered"), "expected_answerable=false"),
        (mutated(expected_answerable=False), "requires question_type"),
        (mutated(status="verified"), "verified_by and verified_on"),
        (mutated(verified_by="someone", verified_on="2026-12-05"), "only verified labels"),
        (mutated(needs_visual_verification=True), "requires a reason"),
        (mutated(needs_visual_verification=True, visual_verification_reason="figure"), "visual_check_pages"),
    ],
)
def test_invalid_records_are_reported(rec, fragment):
    errs = validate_record(rec)
    assert any(fragment in e for e in errs), errs


def test_missing_key_is_reported():
    rec = good()
    del rec["status"]
    assert any("missing keys" in e for e in validate_record(rec))


def test_verified_record_with_reviewer_is_valid():
    rec = mutated(status="verified", verified_by="V", verified_on="2026-12-05")
    assert validate_record(rec) == []


def test_not_covered_record_with_empty_relevant_is_valid():
    rec = mutated(expected_answerable=False, question_type="not-covered", relevant=[])
    assert validate_record(rec) == []


def test_flagged_question_may_have_only_partial_evidence():
    rec = mutated(
        needs_visual_verification=True,
        visual_verification_reason="title-only slide",
        visual_check_pages=[{"source": "a.pdf", "page": 3}],
        relevant=[{"source": "a.pdf", "page": 3, "quote": "T", "support": "partial"}],
    )
    assert validate_record(rec) == []


def test_duplicate_ids_are_reported():
    assert any("duplicate id" in e for e in validate_records([good(), good()]))


def test_check_quotes_finds_missing_and_wrong_page():
    pages = {("a.pdf", 3): "foo X is Y bar"}
    assert check_quotes([good()], pages) == []
    wrong_page = mutated(relevant=[{"source": "a.pdf", "page": 4, "quote": "X is Y", "support": "direct"}])
    assert any("no extractable text" in e for e in check_quotes([wrong_page], pages))
    wrong_quote = mutated(relevant=[{"source": "a.pdf", "page": 3, "quote": "nope", "support": "direct"}])
    assert any("not found verbatim" in e for e in check_quotes([wrong_quote], pages))


# ------------------------------------------------------ the real draft dataset
@pytest.fixture(scope="module")
def records():
    return load_gold()


def test_gold_file_is_schema_valid(records):
    assert validate_records(records) == []


def test_gold_has_expected_shape(records):
    answerable = [r for r in records if r["expected_answerable"]]
    assert len(records) >= 40
    assert len(answerable) >= 40
    assert {r["origin"] for r in records} == {"readme_seed", "drafted_from_documents"}
    # all three documents are exercised
    sources = {e["source"] for r in records for e in r["relevant"]}
    assert len(sources) == 3


def test_every_flagged_question_says_where_to_look(records):
    for r in records:
        if r["needs_visual_verification"]:
            assert r["visual_check_pages"] and r["visual_verification_reason"], r["id"]


def test_every_quote_exists_verbatim_in_the_pdf(records):
    pdfs = list((REPO / "data" / "notes").glob("*.pdf"))
    if len(pdfs) < 3:
        pytest.skip("PDFs not available")
    assert check_quotes(records, load_page_texts()) == []


def test_review_sheet_is_up_to_date(records):
    assert SHEET.read_text(encoding="utf-8").rstrip("\n") == summary_markdown(records).rstrip("\n"), (
        "REVIEW_SHEET.md is stale; run: python -m evaluation.gold summary > evaluation/gold/REVIEW_SHEET.md"
    )


def test_summary_lists_every_question_and_flag(records):
    md = summary_markdown(records)
    for r in records:
        assert f"## {r['id']} " in md
    assert md.count("NEEDS VISUAL CHECK") == sum(r["needs_visual_verification"] for r in records)


def test_gold_path_points_at_committed_file():
    assert GOLD_PATH.exists()
