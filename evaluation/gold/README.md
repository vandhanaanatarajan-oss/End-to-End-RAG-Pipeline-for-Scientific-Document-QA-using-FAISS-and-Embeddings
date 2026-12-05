# Gold set for retrieval evaluation (page-level)

`gold_questions.jsonl` holds one JSON object per line: a question plus the PDF
page(s) that answer it, with a verbatim supporting quote.

**Every label is currently `status: "draft"`.** Draft labels were written by an AI
assistant from the extracted PDF text. Nothing here is ground truth until a human
reviewer has changed the status to `verified`. The evaluation runner must refuse
to score unverified labels unless explicitly told to.

`REVIEW_SHEET.md` is the same data as a readable review sheet (regenerate with
`python -m evaluation.gold summary > evaluation/gold/REVIEW_SHEET.md`; a test fails
if it is out of date).

## Record schema

| Field | Meaning |
|---|---|
| `id` | `q001`, `q002`, ... |
| `question` | The query given to the retriever. |
| `question_type` | `definition`, `factual`, `numeric`, `conceptual`, `comparison` or `not-covered`. |
| `origin` | `readme_seed` (question taken from the project README) or `drafted_from_documents`. |
| `expected_answerable` | `false` only for `not-covered` questions, which have an empty `relevant` list. |
| `relevant` | List of evidence entries (below). |
| `needs_visual_verification` | `true` if the labels cannot be trusted from extracted text alone (figures, title-only slides). |
| `visual_verification_reason`, `visual_check_pages` | Why, and which pages to look at. |
| `reviewer_check_additional_pages` | Pages that mention the topic but were deliberately **not** labelled; decide whether to add them. |
| `labeling_notes` | Rationale and caveats. |
| `status` | `draft` (default), `verified`, or `rejected`. |
| `verified_by`, `verified_on` | Must be set if and only if `status` is `verified`. |

Evidence entry:

```json
{"source": "WK09_DiffusionModelsConditional.pdf", "page": 9,
 "quote": "LAION-5B [2] is ~5000x the size of ImageNET1k(!)", "support": "direct"}
```

* `page` is the **1-based index of the page in the PDF file**, which is what the
  index stores (`metadata["page"]`). It is not necessarily the printed page number
  (the Ho et al. PDF happens to match for pages 1-12).
* `quote` is a verbatim substring of the text the application itself extracts from
  that page (`app.utils.load_pdf_pages`, whitespace-normalised). Quotes were cut out
  of the extracted text mechanically between two anchor phrases, not retyped.
  Ligatures such as "ﬁ" and odd spacing like "timet" are therefore preserved.
  `python -m evaluation.gold validate` re-checks every quote.
* `support`: `direct` means the page's content answers the question. `partial` means
  it is related or supporting, or, for a title-only slide, that the slide matches the
  topic but the answer itself is in a figure that has not been inspected. Metrics
  can be computed counting only `direct` pages (strict) or both (lenient).

## What "quote verified" does and does not mean

The automated check only proves that the quote exists on the labelled page. It does
**not** prove that the page is the right answer, that no other page also answers the
question, or that the question is well posed. Those are the human review.

## How to review

For each question in `REVIEW_SHEET.md`:

1. Open the PDF at the labelled page and confirm the quote is there and answers the question.
2. If `needs_visual_verification` is true, look at the listed pages as images; the
   extracted text is a title only or a figure caption.
3. Look at `reviewer_check_additional_pages` and add or reject them.
4. Search the three PDFs for other pages that answer the question (the same slides
   are repeated across WK08 and WK09, and the Ho paper repeats numbers in its
   tables, captions and appendix). Missing a valid page makes recall look worse than it is.
5. Edit the entry in `gold_questions.jsonl`: fix/add/remove evidence, then set
   `status` to `verified`, `verified_by` to your name and `verified_on` to the date.
   Use `rejected` for questions that should be dropped.
6. Run `python -m evaluation.gold validate`.

## Limitations of page-level relevance

* **Coarse.** A hit means "a chunk from a relevant page was retrieved", not "the
  passage that answers the question was retrieved". With the current chunking
  (one chunk per page for this corpus) the two coincide; once chunks become smaller
  than a page, page-level scoring is more lenient than chunk-level scoring and cannot
  tell which chunk on the page was best.
* **Answers that straddle pages** (e.g. q041, an appendix paragraph that continues on
  the next page) need every page labelled, otherwise a correct chunk can score as a miss.
* **Duplicated content.** The same statement can occur on several pages (WK08 and WK09
  share slides; Ho repeats numbers across table, caption and appendix). Incomplete
  labels turn correct retrievals into misses and understate Recall and MRR;
  over-complete labels do the opposite.
* **Text extraction limits.** Labels come from text that `pypdf` extracts. Content
  inside figures, and equations (which extract as garbled symbols), cannot be labelled
  reliably; such questions are flagged. Two WK08 pages (11 and 12) have no extractable
  text at all and so cannot be retrieved by any text embedding.
* **Small sample.** There are about 49 answerable questions, so each one moves a
  metric by roughly 2 percentage points. Differences between pipeline variants of a
  few points are within noise; report confidence intervals.
* **Question-wording bias.** The questions were drafted from the same text they are
  tested against, so many reuse its wording. That favours lexical retrieval and can
  overstate quality. Adding questions written by someone who has not just read the
  page (and paraphrased ones) would reduce this.
* **`not-covered` questions** have no relevant page, so Recall and MRR are undefined for
  them. They are kept for a separate "does the system retrieve confident-looking
  nonsense" analysis. Their label is an absence claim, which is the hardest kind to
  verify; all four are flagged.
* **Reference-list pages** of the Ho paper (p9-p12) are never labelled relevant and act
  as distractors.
