import os

from loaders.pdf_loader import load_pdf
from splitter.text_splitter import split_documents
from embeddings.embedding import get_embedding_model
from vectordb.chroma_db import create_vector_db
from retriever.retriever import get_retriever


def build_pipeline(pdf_path):

    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    # 1. Load PDF
    documents = load_pdf(pdf_path)

    if not documents:
        raise ValueError("No text found in the uploaded PDF.")

    # 2. Split documents
    chunks = split_documents(documents)

    if not chunks:
        raise ValueError("Unable to generate document chunks.")

    # 3. Load local embedding model
    embedding_model = get_embedding_model()

    # 4. Create vector database
    create_vector_db(chunks, embedding_model)

    # 5. Initialize retriever
    retriever = get_retriever()

    return retriever