"""
ollama_client.py
----------------
Thin wrapper around the local Ollama runtime so the rest of AgroAssist
never has to know how the model is actually being called. Everything
here runs 100% offline against a locally-pulled Gemma 4 E2B model.
"""

import ollama

MODEL_NAME = "gemma4-e2b"  # change this if your local tag differs (see `ollama list`)


def ask_gemma(system_prompt: str, user_prompt: str, stream_to=None) -> str:
    """
    Send a system + user prompt to the local Gemma 4 E2B model via Ollama.

    Parameters
    ----------
    system_prompt : str
        Instructions that shape *how* Gemma should answer (persona, structure, tone).
    user_prompt : str
        The actual farmer question / selected inputs.
    stream_to : streamlit.delta_generator.DeltaGenerator, optional
        If provided (e.g. an st.empty() placeholder), the response is streamed
        token-by-token into it for a live "typing" effect in the UI.

    Returns
    -------
    str
        The full response text.
    """
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    if stream_to is None:
        response = ollama.chat(model=MODEL_NAME, messages=messages)
        return response["message"]["content"]

    # Streaming mode - updates the placeholder as tokens arrive
    full_text = ""
    for chunk in ollama.chat(model=MODEL_NAME, messages=messages, stream=True):
        piece = chunk.get("message", {}).get("content", "")
        full_text += piece
        stream_to.markdown(full_text + "▌")
    stream_to.markdown(full_text)
    return full_text


def check_connection() -> bool:
    """Quick health check used on app startup to confirm Ollama + model are reachable."""
    try:
        ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": "ping"}],
        )
        return True
    except Exception:
        return False
