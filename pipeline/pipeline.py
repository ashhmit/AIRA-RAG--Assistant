from loaders.pdf_loader import load_pdf
from splitter.text_splitter import split_documents
from embeddings.embedding import get_embedding_model
from vectordb.chroma_db import create_vector_db
from retriever.retriever import get_retriever


def build_pipeline(pdf_path):

    documents = load_pdf(pdf_path)

    chunks = split_documents(documents)

    embedding_model = get_embedding_model()

    create_vector_db(chunks, embedding_model)

    retriever = get_retriever()

    return retriever