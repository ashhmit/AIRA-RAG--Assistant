from loaders.pdf_loader import load_pdf
from splitter.text_splitter import split_documents
from embeddings.embedding import get_embedding_model
from vectordb.chroma_db import create_vector_db
from retriever.retriever import get_retriever
from rag.rag_chain import ask_rag


def main():

    print("Loading PDF...")

    documents = load_pdf("data/llm.pdf")

    print("Splitting...")

    chunks = split_documents(documents)

    print("Loading Embeddings...")

    embedding_model = get_embedding_model()

    print("Creating ChromaDB...")

    db = create_vector_db(chunks, embedding_model)

    retriever = get_retriever(db)

    print("\nRAG Chatbot Ready!")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ")

        if question.lower() == "exit":
            break

        docs = retriever.invoke(question)

        answer = ask_rag(question, docs)

        print("\nAssistant:")
        print(answer)
        print()


if __name__ == "__main__":
    main()

