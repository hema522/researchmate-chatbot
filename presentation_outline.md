# ResearchMate AI — Presentation Outline

## Slide 1 — Use Case Objective
Build a research assistant that answers questions from user-provided documents and can supplement answers with current web results.

## Slide 2 — Problem and Approach
Users often switch between files, search engines, and AI chat. ResearchMate combines document retrieval, live search, and a single conversational interface.

## Slide 3 — Architecture
- Streamlit frontend
- Provider abstraction: OpenAI, Groq, Gemini
- File parsing and overlapping chunking
- Local sentence-transformer embeddings and cosine similarity
- Tavily / DuckDuckGo web search
- Prompt assembly and answer generation

## Slide 4 — Features Implemented
- PDF/TXT/MD/CSV upload
- Document indexing and relevant chunk retrieval
- Live web search toggle and source links
- Concise / detailed response styles
- Conversation history and user-facing error handling

## Slide 5 — Challenges and Trade-offs
- Provider API differences
- Parsing files with mixed formatting
- Search service availability
- Compact sentence-transformer model chosen for local semantic retrieval; first deployment run downloads model weights

## Slide 6 — Deployment and Future Work
- GitHub repository
- Streamlit Community Cloud deployment
- Future: semantic embeddings, OCR, tests, streaming, persistent vector database
- Add the final deployed app link here
