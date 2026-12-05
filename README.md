# Diffusion Notes RAG Project

A complete intermediate RAG project built around the uploaded diffusion-model notes and paper PDFs.

## What this project does

This app indexes the following PDFs and lets you ask grounded questions over them:

- `WK08_IntroDiffusionModels.pdf`
- `WK08-9_Ho_Diffusion_NIPS2020.pdf`
- `WK09_DiffusionModelsConditional.pdf`

It is designed around the topics covered in the notes, including:

- forward and reverse diffusion
- why U-Net is used for denoising
- latent diffusion and why Stable Diffusion is called “stable”
- CLIP text encoding
- conditional generation and cross-attention

## Project structure

```text
 diffusion_notes_rag_project/
 ├── app/
 │   ├── __init__.py
 │   ├── api.py
 │   ├── config.py
 │   ├── ingest.py
 │   ├── query.py
 │   ├── rag.py
 │   ├── retrieval.py
 │   ├── schemas.py
 │   └── utils.py
 ├── data/
 │   └── notes/
 │       ├── WK08_IntroDiffusionModels.pdf
 │       ├── WK08-9_Ho_Diffusion_NIPS2020.pdf
 │       └── WK09_DiffusionModelsConditional.pdf
 ├── storage/
 ├── streamlit_app.py
 ├── requirements.txt
 ├── .env.example
 └── README.md
```

## How RAG works here

1. Load each PDF page.
2. Extract text page by page.
3. Split page text into overlapping chunks.
4. Turn chunks into embeddings with `all-MiniLM-L6-v2`.
5. Store embeddings in a FAISS index.
6. At query time, embed the user question.
7. Retrieve the most relevant chunks.
8. Send them to an LLM for answer generation.
9. Return the answer plus source pages.

If no API key is configured, retrieval still works and the app will show the retrieved chunks.

## Setup

### 1. Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add environment variables

```bash
cp .env.example .env
```

Then set:

```env
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4o-mini
```

The API key is optional. Without it, the project still performs retrieval.

## Build the index

From the project root:

```bash
python -m app.ingest
```

Expected output:

```text
Indexed N chunks from 3 PDFs.
Saved index to storage/faiss_index.bin
Saved metadata to storage/metadata.pkl
```

## Run the tests

```bash
pip install -r requirements-dev.txt
pytest
```

## Retrieval evaluation (work in progress)

A page-level gold set for measuring Recall@K and MRR lives in `evaluation/gold/`.
All labels are currently **drafts awaiting human review**; see
`evaluation/gold/README.md`. Check the dataset with:

```bash
python -m evaluation.gold validate
```

## Run the CLI version

```bash
python -m app.query
```

Suggested questions:

- What is the difference between the forward and reverse diffusion process?
- Why is U-Net used in diffusion models?
- Why is Stable Diffusion called stable?
- How does CLIP align text and images?
- What is cross-attention in latent diffusion models?
- What does the Ho et al. paper say about the simplified objective?

## Run the FastAPI version

```bash
uvicorn app.api:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

Example request:

```json
{
  "question": "What is cross-attention in Stable Diffusion?",
  "top_k": 5
}
```

`top_k` must be between 1 and 50 (`MAX_TOP_K` in `app/retrieval.py`). Values outside
that range are rejected with HTTP 422 by the API, raise `ValueError` in
`retrieve_chunks`, and an out-of-range `TOP_K` environment variable fails at startup.

## Run the Streamlit UI

```bash
streamlit run streamlit_app.py
```

## Example learning path with these notes

### Example 1: Forward vs reverse diffusion

Question:

```text
What is the difference between the forward and reverse diffusion process?
```

Expected idea:

- the forward process gradually adds Gaussian noise to data
- the reverse process learns to remove noise step by step and recover samples

### Example 2: Why U-Net

Question:

```text
Why not use a standard classifier in diffusion models?
```

Expected idea:

- diffusion requires noisy image -> noise prediction with the same spatial shape
- U-Net keeps global context while restoring fine details through upsampling and skip connections

### Example 3: Stable Diffusion conditioning

Question:

```text
How does Stable Diffusion use text prompts?
```

Expected idea:

- prompts are encoded with a text encoder such as CLIP
- word representations are fused into the latent U-Net through cross-attention

## Good next improvements

- Add PDF page rendering previews next to each answer.
- Add reranking after FAISS retrieval.
- Add hybrid search with keyword + vector retrieval.
- Add a citation formatter that groups by source and page.
- Add chunk deduplication and semantic chunking.
- Add conversation memory for multi-turn Q&A.

