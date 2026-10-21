from config.config import get_settings

DEFAULT_MODEL = "openai/gpt-oss-120b"

def generate_answer(question, context, history, response_mode, model=None):
    settings = get_settings()
    key = settings["groq_api_key"]

    if not key:
        raise ValueError("GROQ_API_KEY is missing. Configure it in .streamlit/secrets.toml.")

    from groq import Groq

    style = (
        "Be concise and answer directly."
        if response_mode == "Concise"
        else "Give a detailed, structured answer with examples and practical steps where useful."
    )

    system_prompt = f"""You are ResearchMate, a helpful research assistant.
{style}
Use the supplied context when relevant. Do not invent citations or facts.
If the context is insufficient, say so.

Retrieved context:
{context}
"""

    messages = [{"role": "system", "content": system_prompt}]
    messages.extend(history)
    messages.append({"role": "user", "content": question})

    client = Groq(api_key=key)
    response = client.chat.completions.create(
        model=model or DEFAULT_MODEL,
        messages=messages,
        temperature=0.2,
    )

    return response.choices[0].message.content or "I couldn't generate a response."
