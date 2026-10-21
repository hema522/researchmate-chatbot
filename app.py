import streamlit as st
from config.config import get_settings
from models.llm import generate_answer
from utils.rag import index_uploaded_files, retrieve_context
from utils.web_search import search_web

st.set_page_config(page_title="ResearchMate AI", page_icon="🔎", layout="wide")
settings = get_settings()

st.title("🔎 ResearchMate AI")
st.caption("A document-aware research assistant with optional live web search.")

with st.sidebar:
    st.header("Settings")
    st.caption("AI provider: Groq")
    model = st.text_input("Groq model override (optional)", placeholder="Use default model")
    response_mode = st.radio("Response style", ["Concise", "Detailed"], horizontal=True)
    use_web = st.toggle("Enable live web search", value=True)
    st.divider()
    st.subheader("Knowledge base")
    uploads = st.file_uploader(
        "Upload documents",
        type=["pdf", "txt", "md", "csv"],
        accept_multiple_files=True,
        help="Files are processed for this session. Do not upload confidential material unless you are comfortable processing it with your configured services.",
    )
    if st.button("Index documents", type="primary", use_container_width=True):
        if not uploads:
            st.warning("Upload at least one file first.")
        else:
            with st.spinner("Reading and indexing documents..."):
                try:
                    chunks = index_uploaded_files(uploads)
                    st.session_state["document_chunks"] = chunks
                    st.session_state["indexed_names"] = [f.name for f in uploads]
                    st.success(f"Indexed {len(chunks)} text chunks.")
                except Exception as exc:
                    st.error(f"Could not index documents: {exc}")
    if st.session_state.get("indexed_names"):
        st.caption("Indexed: " + ", ".join(st.session_state["indexed_names"]))
    if st.button("Clear conversation", use_container_width=True):
        st.session_state["messages"] = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "document_chunks" not in st.session_state:
    st.session_state["document_chunks"] = []

with st.expander("Groq API configuration", expanded=False):
    st.markdown(
        "Configure your Groq API key in "
        "`.streamlit/secrets.toml`. Never commit your API key to GitHub."
    )
for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            with st.expander("Sources"):
                for source in message["sources"]:
                    st.markdown(f"- [{source['title']}]({source['url']})")

prompt = st.chat_input("Ask a question about your documents or the wider web...")
if prompt:
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        answer_slot = st.empty()
        source_slot = st.container()
        try:
            with st.spinner("Researching and composing an answer..."):
                doc_context, doc_sources = retrieve_context(
                    prompt, st.session_state["document_chunks"]
                )
                web_results = []
                if use_web:
                    web_results = search_web(prompt, max_results=5)
                context_parts = []
                if doc_context:
                    context_parts.append("DOCUMENT EXCERPTS:\n" + doc_context)
                if web_results:
                    formatted = "\n\n".join(
                        f"Title: {x['title']}\nURL: {x['url']}\nSnippet: {x['snippet']}"
                        for x in web_results
                    )
                    context_parts.append("LIVE WEB SEARCH RESULTS:\n" + formatted)
                context = "\n\n".join(context_parts) or "No external context was retrieved."
                history = [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state["messages"][-8:-1]
                ]
                answer = generate_answer(
                    model=model.strip() or None,
                    question=prompt,
                    context=context,
                    history=history,
                    response_mode=response_mode,
                )
                answer_slot.markdown(answer)
                sources = []
                seen = set()
                for item in doc_sources + web_results:
                    url = item.get("url", "")
                    if url and url not in seen:
                        seen.add(url)
                        sources.append(item)
                if sources:
                    with source_slot:
                        with st.expander("Sources used"):
                            for item in sources:
                                st.markdown(f"- [{item.get('title', 'Source')}]({item['url']})")
                st.session_state["messages"].append(
                    {"role": "assistant", "content": answer, "sources": sources}
                )
        except Exception as exc:
            error = f"**Something went wrong:** {exc}\n\nCheck your selected provider and API key in the app secrets."
            answer_slot.error(error)
            st.session_state["messages"].append(
                {"role": "assistant", "content": error, "sources": []}
            )

st.caption("ResearchMate is a prototype. Verify important claims against cited sources.")
