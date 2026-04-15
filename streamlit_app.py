from __future__ import annotations

import streamlit as st

from app.rag import DiffusionNotesRAG

st.set_page_config(page_title="Diffusion Notes RAG", page_icon="📘", layout="wide")
st.title("📘 Diffusion Notes RAG")
st.caption("Ask questions over the uploaded diffusion lecture notes and paper PDFs.")

@st.cache_resource
def get_rag() -> DiffusionNotesRAG:
    return DiffusionNotesRAG()

rag = get_rag()

sample_questions = [
    "What is the difference between the forward and reverse diffusion process?",
    "Why is U-Net used in diffusion models?",
    "Why is Stable Diffusion called stable?",
    "How does CLIP help conditional generation in Stable Diffusion?",
    "What is cross-attention in latent diffusion models?",
]

selected = st.selectbox("Try a sample question", [""] + sample_questions)
question = st.text_input("Your question", value=selected)

top_k = st.slider("Top-k retrieved chunks", min_value=3, max_value=8, value=5)

if st.button("Ask") and question.strip():
    with st.spinner("Retrieving and generating..."):
        result = rag.ask(question, top_k=top_k)

    st.subheader("Answer")
    st.write(result["answer"])

    st.subheader("Retrieved chunks")
    for src in result["sources"]:
        with st.expander(f"{src['source']} | page {src['page']} | chunk {src['chunk_id']} | score={src['score']:.4f}"):
            st.write(src["text"])
