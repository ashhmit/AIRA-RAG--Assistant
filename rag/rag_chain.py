import streamlit as st
import time
from llm.mistral_llm import get_llm


def ask_rag(question, docs):

    llm = get_llm()

    # Limit context to avoid unnecessarily large prompts
    context = "\n\n".join(
        doc.page_content for doc in docs[:3]
    )

    prompt = f"""
You are a helpful AI Assistant.

Answer the question using ONLY the provided context.
If the answer is not available in the context, clearly say:
"The information is not available in the uploaded document."

Context:
{context}

Question:
{question}

Answer:
"""

    # Retry with exponential backoff
    for attempt in range(3):

        try:
            response = llm.invoke(prompt)
            return response.content

        except Exception as e:

            error_message = str(e)

            if "429" in error_message or "rate_limit" in error_message:

                if attempt < 2:
                    time.sleep(2 ** (attempt + 1))
                else:
                    return (
                        "AIRA is temporarily busy because the "
                        "Mistral API rate limit has been reached. "
                        "Please wait and try again."
                    )

            else:
                st.error(f"Response generation failed: {e}")
                return None

    return None