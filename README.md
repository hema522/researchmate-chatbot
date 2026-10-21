# ResearchMate AI — Document + Web Research Chatbot

ResearchMate is a Streamlit chatbot prototype for the NeoStats AI Engineer assessment. It combines document retrieval (RAG-style workflow), optional live web search, multiple LLM providers, and concise/detailed response modes.

## Features

- Provider selector: OpenAI, Groq, or Google Gemini
- Upload PDF, TXT, Markdown, and CSV documents
- Chunking and neural sentence embeddings (`all-MiniLM-L6-v2`) with cosine-similarity retrieval
- Optional live web search through Tavily, with DuckDuckGo fallback
- Concise and detailed answer modes
- Conversation history and source links
- Secrets loaded from environment variables or Streamlit secrets

## Architecture

```text
app.py
 ├── config/config.py       API keys and configuration
 ├── models/llm.py          OpenAI / Groq / Gemini response generation
 ├── models/embeddings.py   Local TF-IDF vectorization and similarity ranking
 └── utils/
     ├── rag.py             Document extraction, chunking, retrieval
     └── web_search.py      Tavily / DuckDuckGo search
```

## Run locally

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies:

   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

4. Set at least one LLM provider key. Copy `.env.example` to `.env` and export the desired key in your shell, or create `.streamlit/secrets.toml`:

   ```toml
   OPENAI_API_KEY = "your-key"
   GROQ_API_KEY = "your-key"
   GEMINI_API_KEY = "your-key"
   TAVILY_API_KEY = "your-key"
   ```

   The app reads environment variables and Streamlit secrets; it does not automatically parse `.env`. For local use, either export variables or use Streamlit secrets.

5. Start the app:

   ```bash
   streamlit run app.py
   ```

## Deploy to Streamlit Community Cloud

1. Push the project to a public or appropriately shared GitHub repository.
2. Create a new app at https://share.streamlit.io/ and select the repository, branch, and `app.py`.
3. In the app's **Settings → Secrets**, add one LLM key and optionally `TAVILY_API_KEY`.
4. Deploy and test uploads, web search, and both response modes.
5. Copy the public app URL for your presentation.

## Security notes

- Never commit API keys or `.streamlit/secrets.toml`.
- Uploaded documents are processed in the running app session; avoid uploading confidential or regulated data.
- Live web search can fail due to provider/network limits. Verify important claims from source links.
- This prototype uses TF-IDF retrieval as a lightweight local vector-space baseline. It is not a neural embedding model. If the assessment strictly requires semantic embeddings, replace `models/embeddings.py` with a sentence-transformers or API-based embedding implementation.

## Suggested demo flow

1. Ask a general question with web search enabled.
2. Upload a small PDF or text file and click **Index documents**.
3. Ask a question answered by the uploaded document; inspect source references.
4. Toggle concise vs detailed and compare the answer.
5. Demonstrate provider selection and show the deployed app URL.

## Presentation outline

1. **Use case objective:** ResearchMate helps users answer questions grounded in their own documents and current web information.
2. **Approach:** Streamlit UI, provider abstraction, document extraction/chunking, similarity retrieval, web search, grounded prompt.
3. **Solution:** Modular Python implementation with session-based history and citations.
4. **Features:** RAG workflow, live search, provider switch, response styles, source links.
5. **Challenges:** API key configuration, inconsistent file formats, retrieval relevance, search availability.
6. **Deployment:** GitHub repository, Streamlit Cloud URL, future improvements.

## Limitations / future work

- Add persistent vector storage to avoid re-embedding chunks after app restarts.
- Add OCR for scanned PDFs, persistent vector storage, file deletion, and tests.
- Add streaming output and more robust source-quality filtering.
- Add provider-specific model validation and retry/rate-limit handling.
