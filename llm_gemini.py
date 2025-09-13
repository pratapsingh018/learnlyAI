# llm_gemini.py
import os
import google.generativeai as genai

MODEL_TEXT = "gemini-1.5-flash"

def _configure():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not set. Add it in .streamlit/secrets.toml or env.")
    genai.configure(api_key=api_key)

def summarize_text(doc_text: str, title: str = "Untitled") -> str:
    """
    Summarizes a document into abstract, highlights, key terms, and sample exam questions.
    """
    _configure()
    model = genai.GenerativeModel(MODEL_TEXT)

    safe_text = (doc_text or "")[:150_000]  # trim to safe length

    prompt = f"""
You are a precise research assistant. Using ONLY the text below, produce:
1) One-paragraph abstract (3–5 sentences)
2) 5–8 bullet highlights
3) Key terms with one-line definitions
4) 3 potential exam questions

Keep it concise, accurate, and useful for revision.
Document Title: {title}
"""
    resp = model.generate_content([prompt, safe_text])
    return resp.text or "No summary produced."
