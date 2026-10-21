import io
import re
from models.embeddings import rank_chunks

def _read_upload(upload):
    name = upload.name
    data = upload.getvalue()
    suffix = name.lower().rsplit(".", 1)[-1] if "." in name else ""
    if suffix == "pdf":
        from pypdf import PdfReader
        reader = PdfReader(io.BytesIO(data))
        pages = []
        for page_num, page in enumerate(reader.pages, start=1):
            pages.append((page.extract_text() or "", page_num))
        return [(text, f"{name} — page {page_num}") for text, page_num in pages]
    text = data.decode("utf-8", errors="replace")
    return [(text, name)]

def _chunk_text(text, chunk_size=900, overlap=150):
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = min(len(text), start + chunk_size)
        if end < len(text):
            boundary = text.rfind(" ", start + chunk_size // 2, end)
            if boundary > start:
                end = boundary
        chunks.append(text[start:end].strip())
        if end >= len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks

def index_uploaded_files(uploads):
    indexed = []
    for upload in uploads:
        for text, source in _read_upload(upload):
            for i, chunk in enumerate(_chunk_text(text)):
                indexed.append({
                    "text": chunk,
                    "source": source,
                    "chunk_id": i + 1,
                    "url": "",
                    "title": source,
                })
    if not indexed:
        raise ValueError("No extractable text found. Scanned PDFs may need OCR first.")
    return indexed

def retrieve_context(query, chunks, top_k=4):
    ranked = rank_chunks(query, chunks, top_k=top_k)
    context = "\n\n".join(
        f"[Source: {x['source']}, chunk {x['chunk_id']}]\n{x['text']}"
        for x in ranked
    )
    sources = []
    seen = set()
    for x in ranked:
        if x["source"] not in seen:
            seen.add(x["source"])
            sources.append({"title": x["source"], "url": x.get("url", "")})
    return context, sources
