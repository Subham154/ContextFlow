# ContextFlow

AI-powered document intelligence platform built with Python, LangChain, ChromaDB, Ollama, and Mistral.

## Features

- PDF document upload
- Automatic text extraction
- Intelligent document chunking
- Local embeddings generation
- Chroma vector database
- Semantic retrieval
- AI-powered question answering
- Fully local execution (no OpenAI API required)

## Tech Stack

- Python
- Streamlit
- LangChain
- ChromaDB
- Sentence Transformers
- Ollama
- Mistral

## Architecture

PDF
↓
Text Extraction
↓
Chunking
↓
Embeddings
↓
Vector Store
↓
Semantic Search
↓
Local Mistral LLM
↓
AI Answer

## Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Screenshot

(Add screenshot here)
