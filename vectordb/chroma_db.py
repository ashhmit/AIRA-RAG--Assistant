from langchain_chroma import Chroma

def create_vector_db(chunks, embedding_model):

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory="chroma_db"
    )

    return db