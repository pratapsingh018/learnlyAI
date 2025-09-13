# learnlyAI

An AI-powered app that helps students and professionals summarize, analyze, and query PDFs while tracking their study sessions. Built with Streamlit + Google Gemini + SQLite.

# Features

PDF Summarization: Upload any PDF and get a concise abstract, highlights, and key terms.

RAG Q&A: Ask questions about your uploaded docs, with answers grounded in context chunks.

Study Tracker: Log your study sessions and visualize your progress with Plotly charts.

Notes: Save summaries and insights, then export them as CSV.

One-Click Deployment: Works locally or in the cloud (Streamlit Community / Hugging Face Spaces).

# Tech Stack

Streamlit
 — UI & dashboard

Google Gemini 1.5 Flash
 — Summarization + embeddings + Q&A

SQLite / Supabase (optional)
 — Document & study session storage

PyPDF2
 — PDF text extraction

Plotly
 — Interactive analytics

# Installation

Clone the repo:

git clone https://github.com/<your-username>/study-assistant.git
cd study-assistant


Create virtual environment & install dependencies:

python -m venv venv
source venv/bin/activate     # Windows: venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt


Run locally:

streamlit run app.py

# Configuration

Create .streamlit/secrets.toml and add:

GEMINI_API_KEY = "your_api_key_here"
DB_URL = "sqlite:///study_buddy.db"

# Deployment
Option A — Streamlit Cloud

Push repo to GitHub

Go to share.streamlit.io
 → “New app” → select repo/branch

Add GEMINI_API_KEY and DB_URL under Secrets

# Deploy 

Option B — Hugging Face Spaces

Create a new Streamlit Space

Upload repo files

Add secrets in Space settings

Deploy

#  Screenshots (to add later)

Upload & Summarize Tab: PDF → instant summary

Ask Questions Tab: Q&A with chunk citations

Study Tracker Tab: Visualize study time

Notes Tab: Saved highlights & exports

# Roadmap

 Supabase integration for multi-user persistence

 Flashcards + Anki export

 Section-aware chunking

 Markdown → PDF export for summaries

 Basic authentication

# Author

Built by Akshat Singh as a GenAI + Streamlit showcase project.