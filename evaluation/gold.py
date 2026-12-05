"""Load, validate and summarise the page-level gold set.

Conventions (see evaluation/gold/README.md):
  * ``page`` is the 1-based index of the page in the PDF file, NOT a printed
    page number.
  * ``quote`` is a verbatim substring of the text the application itself
    extracts from that page (``app.utils.load_pdf_pages``), compared after
    whitespace normalisation.
  * A label is only trusted once ``status == "verified"`` with a named reviewer.

Usage:
    python -m evaluation.gold validate
    python -m evaluation.gold summary
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

GOLD_PATH = Path(__file__).resolve().parent / "gold" / "gold_questions.jsonl"

QUESTION_TYPES = {
    "definition", "factual", "numeric", "conceptual", "comparison", "not-covered",
}
ORIGINS = {"readme_seed", "drafted_from_documents"}
STATUSES = {"draft", "verified", "rejected"}
SUPPORT_LEVELS = {"direct", "partial"}
MAX_QUOTE_CHARS = 600

REQUIRED_KEYS = {
    "id", "question", "question_type", "origin", "expected_answerable",
    "relevant", "needs_visual_verification", "visual_verification_reason",
    "visual_check_pages", "reviewer_check_additional_pages", "labeling_notes",
    "status", "verified_by", "verified_on",
}
_ID_RE = re.compile(r"^q\d{3}$")


def normalise_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def quote_in_page(quote: str, page_text: str) -> bool:
    """True if ``quote`` occurs verbatim in ``page_text`` (whitespace-insensitive)."""
    q = normalise_ws(quote)
    return bool(q) and q in normalise_ws(page_text)


def load_gold(path: Path = GOLD_PATH) -> List[Dict]:
    records = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{n}: invalid JSON: {exc}") from exc
    return records


def validate_record(rec: Dict) -> List[str]:
    """Return a list of schema problems for one record (empty list = valid)."""
    errs: List[str] = []
    rid = rec.get("id", "<no id>")

    missing = REQUIRED_KEYS - set(rec)
    if missing:
        return [f"{rid}: missing keys {sorted(missing)}"]
    extra = set(rec) - REQUIRED_KEYS
    if extra:
        errs.append(f"{rid}: unexpected keys {sorted(extra)}")

    if not isinstance(rid, str) or not _ID_RE.match(rid):
        errs.append(f"{rid}: id must look like q001")
    if not isinstance(rec["question"], str) or not rec["question"].strip():
        errs.append(f"{rid}: empty question")
    if rec["question_type"] not in QUESTION_TYPES:
        errs.append(f"{rid}: bad question_type {rec['question_type']!r}")
    if rec["origin"] not in ORIGINS:
        errs.append(f"{rid}: bad origin {rec['origin']!r}")
    if not isinstance(rec["expected_answerable"], bool):
        errs.append(f"{rid}: expected_answerable must be a bool")
    if not isinstance(rec["needs_visual_verification"], bool):
        errs.append(f"{rid}: needs_visual_verification must be a bool")

    rel = rec["relevant"]
    if not isinstance(rel, list):
        errs.append(f"{rid}: relevant must be a list")
        rel = []
    if rec["expected_answerable"] is True:
        if not rel:
            errs.append(f"{rid}: answerable question has no relevant pages")
        elif not any(r.get("support") == "direct" for r in rel) and not rec["needs_visual_verification"]:
            # Flagged questions may hold only 'partial' (title-only) matches until
            # a reviewer has looked at the figures and upgraded one to 'direct'.
            errs.append(f"{rid}: needs at least one 'direct' evidence entry")
        if rec["question_type"] == "not-covered":
            errs.append(f"{rid}: not-covered questions must have expected_answerable=false")
    elif rec["expected_answerable"] is False:
        if rel:
            errs.append(f"{rid}: unanswerable question must have empty relevant list")
        if rec["question_type"] != "not-covered":
            errs.append(f"{rid}: expected_answerable=false requires question_type 'not-covered'")

    for i, r in enumerate(rel):
        tag = f"{rid}.relevant[{i}]"
        for key in ("source", "page", "quote", "support"):
            if key not in r:
                errs.append(f"{tag}: missing {key}")
        if errs and any(e.startswith(tag) for e in errs):
            continue
        if not isinstance(r["source"], str) or not r["source"].endswith(".pdf"):
            errs.append(f"{tag}: source must be a .pdf file name")
        if not isinstance(r["page"], int) or isinstance(r["page"], bool) or r["page"] < 1:
            errs.append(f"{tag}: page must be an int >= 1")
        if not isinstance(r["quote"], str) or not r["quote"].strip():
            errs.append(f"{tag}: empty quote")
        elif len(r["quote"]) > MAX_QUOTE_CHARS:
            errs.append(f"{tag}: quote longer than {MAX_QUOTE_CHARS} chars")
        if r["support"] not in SUPPORT_LEVELS:
            errs.append(f"{tag}: bad support {r['support']!r}")

    for key in ("visual_check_pages", "reviewer_check_additional_pages"):
        pages = rec[key]
        if not isinstance(pages, list):
            errs.append(f"{rid}: {key} must be a list")
            continue
        for p in pages:
            if not (isinstance(p, dict) and isinstance(p.get("source"), str)
                    and isinstance(p.get("page"), int) and p["page"] >= 1):
                errs.append(f"{rid}: {key} entries need source and page >= 1")

    if rec["needs_visual_verification"] is True:
        if not (isinstance(rec["visual_verification_reason"], str)
                and rec["visual_verification_reason"].strip()):
            errs.append(f"{rid}: needs_visual_verification requires a reason")
        if not rec["visual_check_pages"]:
            errs.append(f"{rid}: needs_visual_verification requires visual_check_pages")

    if rec["status"] not in STATUSES:
        errs.append(f"{rid}: bad status {rec['status']!r}")
    elif rec["status"] == "verified":
        if not rec["verified_by"] or not rec["verified_on"]:
            errs.append(f"{rid}: verified labels need verified_by and verified_on")
    elif rec["verified_by"] or rec["verified_on"]:
        errs.append(f"{rid}: only verified labels may carry verified_by/verified_on")

    return errs


def validate_records(records: Sequence[Dict]) -> List[str]:
    errs: List[str] = []
    seen = Counter(r.get("id") for r in records)
    errs += [f"duplicate id {i}" for i, n in seen.items() if n > 1]
    for rec in records:
        errs += validate_record(rec)
    return errs


def load_page_texts(data_dir: Optional[Path] = None) -> Dict[Tuple[str, int], str]:
    """Page text exactly as the application's ingestion would see it."""
    from app.utils import load_pdf_pages  # local import: needs pypdf only

    if data_dir is None:
        from pathlib import Path as _P
        data_dir = _P(__file__).resolve().parent.parent / "data" / "notes"
    texts: Dict[Tuple[str, int], str] = {}
    for pdf in sorted(Path(data_dir).glob("*.pdf")):
        for page in load_pdf_pages(pdf):
            texts[(page["source"], page["page"])] = page["text"]
    return texts


def check_quotes(records: Iterable[Dict], page_texts: Dict[Tuple[str, int], str]) -> List[str]:
    """Every quote must exist verbatim on the page it is attached to."""
    errs: List[str] = []
    for rec in records:
        for r in rec.get("relevant", []):
            key = (r["source"], r["page"])
            if key not in page_texts:
                errs.append(f"{rec['id']}: {r['source']} p.{r['page']} has no extractable text")
            elif not quote_in_page(r["quote"], page_texts[key]):
                errs.append(f"{rec['id']}: quote not found verbatim on {r['source']} p.{r['page']}")
    return errs


def _short(source: str) -> str:
    if source.startswith("WK08-9"):
        return "Ho2020"
    return source.split("_")[0]


def summary_markdown(records: Sequence[Dict]) -> str:
    """Review sheet: one block per question with pages and supporting quotes."""
    status = Counter(r["status"] for r in records)
    flagged = [r for r in records if r["needs_visual_verification"]]
    lines = [
        "# Gold set review sheet",
        "",
        f"Questions: {len(records)}  |  "
        + "  ".join(f"{k}: {v}" for k, v in sorted(status.items()))
        + f"  |  flagged for visual verification: {len(flagged)}",
        "",
        "Pages are 1-based PDF page indices (not printed page numbers). "
        "`direct` = the page answers the question; `partial` = related/supporting.",
        "",
    ]
    for r in records:
        flag = "  ⚠ NEEDS VISUAL CHECK" if r["needs_visual_verification"] else ""
        lines.append(f"## {r['id']} [{r['question_type']}] {r['question']}{flag}")
        lines.append(f"status: **{r['status']}**  |  origin: {r['origin']}")
        if not r["expected_answerable"]:
            lines.append("- expected: NOT covered by the documents (no relevant page)")
        for ev in r["relevant"]:
            lines.append(f"- **{_short(ev['source'])} p.{ev['page']}** ({ev['support']}): “{ev['quote']}”")
        if r["needs_visual_verification"]:
            pages = ", ".join(f"{_short(p['source'])} p.{p['page']}" for p in r["visual_check_pages"])
            lines.append(f"- ⚠ look at: {pages} — {r['visual_verification_reason']}")
        if r["reviewer_check_additional_pages"]:
            pages = ", ".join(f"{_short(p['source'])} p.{p['page']}" for p in r["reviewer_check_additional_pages"])
            lines.append(f"- also consider (not labelled): {pages}")
        if r["labeling_notes"]:
            lines.append(f"- note: {r['labeling_notes']}")
        lines.append("")
    return "\n".join(lines)


def main(argv: Sequence[str]) -> int:
    cmd = argv[0] if argv else "validate"
    records = load_gold()
    errs = validate_records(records)
    if cmd == "validate":
        errs += check_quotes(records, load_page_texts())
        if errs:
            print("\n".join(errs))
            print(f"\nFAILED: {len(errs)} problem(s)")
            return 1
        status = Counter(r["status"] for r in records)
        print(f"OK: {len(records)} questions, all schema and quote checks pass; statuses: {dict(status)}")
        return 0
    if cmd == "summary":
        if errs:
            print("\n".join(errs))
            return 1
        print(summary_markdown(records))
        return 0
    print(f"unknown command {cmd!r}; use 'validate' or 'summary'")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
