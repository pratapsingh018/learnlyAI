import streamlit as st
from pdf_utils import extract_text
from llm_gemini import summarize_text

st.set_page_config(page_title="LearnlyAI", page_icon=":books:", layout="wide")

st.title("LearnlyAI :books:")
st.caption("Upload a PDF → extract text → get AI summary")

# (Optional) pull secrets into env for google-generativeai
if "GEMINI_API_KEY" in st.secrets:
    import os
    os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]

pdf = st.file_uploader("Upload a PDF", type=["pdf"])
if pdf:
    st.success(f"Uploaded: {pdf.name}")

    # Extract text
    with st.spinner("Extracting text..."):
        text = extract_text(pdf.read())

    st.subheader("Extracted Text (preview)")
    st.write(text[:600] + ("..." if len(text) > 600 else ""))

    # Summarize
    if st.button("✨ Summarize with Gemini"):
        with st.spinner("Summarizing..."):
            try:
                summary = summarize_text(text, title=pdf.name)
                st.subheader("AI Summary")
                st.markdown(summary)
            except Exception as e:
                st.error(f"Summary failed: {e}")
