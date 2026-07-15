from llm.mistral_llm import get_llm


def ask_rag(question, docs):
    llm = get_llm()

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are an AI assistant.

Answer ONLY using the context below.

If the answer is not present,
reply:
"I don't know based on the provided document."

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content