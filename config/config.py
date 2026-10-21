import os
import streamlit as st

def get_secret(name: str, default: str = "") -> str:
    try:
        value = st.secrets.get(name, default)
        if value:
            return str(value)
    except Exception:
        pass
    return os.getenv(name, default)

def get_settings() -> dict:
    return {
        "openai_api_key": get_secret("OPENAI_API_KEY"),
        "groq_api_key": get_secret("GROQ_API_KEY"),
        "gemini_api_key": get_secret("GEMINI_API_KEY"),
        "tavily_api_key": get_secret("TAVILY_API_KEY"),
    }
