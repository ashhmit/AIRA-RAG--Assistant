from llm.mistral_llm import get_llm


def ask_rag(question, docs):

    llm = get_llm()

    context = "\n\n".join(
        doc.page_content for doc in docs
    )

    prompt = f"""
You are a helpful AI Assistant.

Use ONLY the context below.

Context:

{context}

Question:

{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content