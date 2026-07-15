# 🤖 AIRA - RAG Assistant

AIRA is a Retrieval-Augmented Generation (RAG) assistant that answers questions from custom PDF documents using semantic search and a Large Language Model.

## Features

- Upload PDF documents
- Automatic text chunking
- Embedding generation
- ChromaDB vector database
- Semantic similarity search
- Context-aware responses
- Streamlit user interface

## Tech Stack

- Python
- Streamlit
- LangChain
- ChromaDB
- Sentence Transformers
- Mistral LLM

## Project Workflow

1. Upload PDF
2. Extract text
3. Split into chunks
4. Generate embeddings
5. Store embeddings in ChromaDB
6. Retrieve relevant chunks
7. Generate response using Mistral

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/AIRA-RAG-Assistant.git

cd AIRA-RAG-Assistant

pip install -r requirements.txt

streamlit run app.py
```

## Folder Structure

```
app.py
ingest.py
rag.py
requirements.txt
README.md
```

## Future Improvements

- Chat history
- Multiple document support
- Voice assistant
- Image understanding
- Hybrid search
- Agentic AI integration


#Live Demo

https://aira-rag--assistant-akcicj5lczfvxeov8age2p.streamlit.app/

## Author

Ashmit Sonkar
