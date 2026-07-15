import os
import shutil
import streamlit as st

from pipeline.pipeline import build_pipeline
from rag.rag_chain import ask_rag
from ui.theme import load_theme

# ---------------------------------
# PAGE CONFIG
# ---------------------------------

st.set_page_config(
    page_title="AIRA RAG Assistant",
    page_icon="🤖",
    layout="wide"
)

load_theme()

# ---------------------------------
# SESSION STATE
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "👋 Hello I am AIRA RAG Assistant! Upload a PDF and ask me anything."
        }
    ]

if "retriever" not in st.session_state:
    st.session_state.retriever = None

# ---------------------------------
# SIDEBAR
# ---------------------------------

with st.sidebar:

    st.title("📂 Documents")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_file is not None:

        os.makedirs("data", exist_ok=True)

        save_path = os.path.join(
            "data",
            uploaded_file.name
        )

        with open(save_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        # Remove old vector database
       # if os.path.exists("chroma_db"):
       #     shutil.rmtree("chroma_db")

        with st.spinner("Building Knowledge Base..."):

            retriever = build_pipeline(save_path)

            st.session_state.retriever = retriever

        st.success("✅ Knowledge Base Created!")

    st.divider()

    st.subheader("Available PDFs")

    if os.path.exists("data"):

        pdfs = [
            f for f in os.listdir("data")
            if f.endswith(".pdf")
        ]

        if pdfs:

            for pdf in pdfs:
                st.write("📄", pdf)

        else:
            st.info("No PDF found.")

    st.divider()

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Chat cleared."
            }
        ]

        st.rerun()

# ---------------------------------
# HEADER
# ---------------------------------

st.markdown(
"""
<h1 style='text-align:center'>
🤖 AIRA RAG Assistant
</h1>

<p style='text-align:center;color:gray'>
Powered by LangChain • ChromaDB • Mistral AI
</p>
""",
unsafe_allow_html=True
)

# ---------------------------------
# DISPLAY CHAT
# ---------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# ---------------------------------
# CHAT INPUT
# ---------------------------------

prompt = st.chat_input(
    "Ask anything about your PDF..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # ---------------------------------
    # RAG
    # ---------------------------------

    if st.session_state.retriever is None:

        response = "⚠ Please upload a PDF first."

    else:

        with st.spinner("Searching document..."):

            docs = st.session_state.retriever.invoke(prompt)

            response = ask_rag(
                prompt,
                docs
            )

    with st.chat_message("assistant"):

        st.markdown(response)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":response
        }
    )

