from langchain_chroma import Chroma

from embeddings.embedding import get_embedding_model


def get_retriever():

    embedding_model = get_embedding_model()

    db = Chroma(

        persist_directory="chroma_db",

        embedding_function=embedding_model

    )

    return db.as_retriever(
        search_kwargs={"k":3}
    )