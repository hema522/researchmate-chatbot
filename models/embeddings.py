"""Neural sentence embeddings and cosine-similarity retrieval."""
import numpy as np
import streamlit as st
from sentence_transformers import SentenceTransformer

@st.cache_resource(show_spinner="Loading semantic embedding model...")
def _get_model():
    # First run downloads the compact model; subsequent calls reuse it.
    return SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def rank_chunks(query, chunks, top_k=4):
    if not chunks:
        return []
    model = _get_model()
    texts = [chunk["text"] for chunk in chunks]
    document_vectors = model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
    query_vector = model.encode([query], normalize_embeddings=True, show_progress_bar=False)
    scores = np.dot(document_vectors, query_vector[0])
    ranked = np.argsort(scores)[::-1]
    return [chunks[int(i)] for i in ranked[:top_k] if float(scores[i]) > 0.15]
