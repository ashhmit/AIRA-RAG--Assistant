import os
import streamlit as st

from pipeline.pipeline import build_pipeline
from llm.mistral_llm import get_llm


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AIRA - AI PDF Assistant",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.main {
    background-color: #f8f9fc;
}

.stButton button {
    width: 100%;
    border-radius: 8px;
    font-weight: bold;
}

.chat-message {
    padding: 15px;
    border-radius: 10px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "retriever" not in st.session_state:
    st.session_state.retriever = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "processed_file" not in st.session_state:
    st.session_state.processed_file = None


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🤖 AIRA")

    st.caption("Your Personal AI Document Assistant")

    st.divider()

    st.subheader("📄 Upload Document")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.success(f"Selected: {uploaded_file.name}")

        if st.button("🚀 Process PDF"):

            try:

                os.makedirs("data", exist_ok=True)

                safe_filename = os.path.basename(
                    uploaded_file.name
                )

                pdf_path = os.path.join(
                    "data",
                    safe_filename
                )

                # Save uploaded PDF
                with open(pdf_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                with st.spinner("AIRA is processing your PDF..."):

                    retriever = build_pipeline(pdf_path)

                    st.session_state.retriever = retriever

                    st.session_state.processed_file = safe_filename

                    st.session_state.chat_history = []

                st.success("PDF processed successfully!")

                st.rerun()

            except Exception as e:

                st.error(
                    f"PDF Processing Error: {str(e)}"
                )

    st.divider()

    if st.session_state.processed_file:

        st.success(
            f"Active Document: {st.session_state.processed_file}"
        )

    if st.button("🗑️ Clear Chat"):

        st.session_state.chat_history = []

        st.rerun()


# ==========================================
# MAIN INTERFACE
# ==========================================

st.title("🤖 AIRA - AI PDF Assistant")

st.markdown(
    "Ask questions about your uploaded PDF "
    "and get intelligent answers."
)

st.divider()


# ==========================================
# CHECK DOCUMENT
# ==========================================

if st.session_state.retriever is None:

    st.info(
        "👈 Please upload a PDF from the sidebar "
        "and click Process PDF."
    )

    st.stop()


# ==========================================
# DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==========================================
# USER QUESTION
# ==========================================

user_question = st.chat_input(
    "Ask anything about your PDF..."
)


if user_question:

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.markdown(user_question)

    try:

        with st.chat_message("assistant"):

            with st.spinner("AIRA is thinking..."):

                # 1. Retrieve relevant documents
                documents = st.session_state.retriever.invoke(
                    user_question
                )

                if not documents:

                    answer = (
                        "I couldn't find relevant information "
                        "in your uploaded PDF."
                    )

                else:

                    # 2. Prepare context
                    context = "\n\n".join(
                        doc.page_content
                        for doc in documents
                    )

                    # 3. Initialize Mistral LLM
                    llm = get_llm()

                    # 4. Prepare prompt
                    prompt = f"""
You are AIRA, an intelligent AI document assistant.

Answer the user's question using ONLY the information
provided in the context below.

Instructions:
- Give accurate and relevant answers.
- Use simple and clear language.
- If the answer is not available in the context,
  clearly say that you could not find it in the PDF.
- Do not invent information.

CONTEXT:
{context}

USER QUESTION:
{user_question}

ANSWER:
"""

                    # 5. Generate response
                    response = llm.invoke(prompt)

                    answer = response.content

                # 6. Display answer
                st.markdown(answer)

                # 7. Display source documents
                if documents:

                    with st.expander("📚 View Source Documents"):

                        for index, doc in enumerate(documents):

                            page = doc.metadata.get(
                                "page",
                                "Unknown"
                            )

                            st.markdown(
                                f"**Source {index + 1} | Page {page}**"
                            )

                            st.write(doc.page_content)

                            st.divider()

        # Save assistant response
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:

        error_message = str(e)

        if (
            "429" in error_message
            or "rate_limit" in error_message.lower()
        ):

            st.error(
                "⚠️ AIRA is temporarily busy because "
                "the Mistral API rate limit has been reached. "
                "Please wait and try again."
            )

        else:

            st.error(f"AIRA Error: {error_message}")


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AIRA | Powered by LangChain, ChromaDB, "
    "Sentence Transformers and Mistral AI"
)