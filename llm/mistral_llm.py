import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm():

    # Get API key from Streamlit Secrets
    api_key = None

    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except Exception:
        pass

    # Fallback to local .env
    if not api_key:
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found")

    # Initialize Groq model
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0,
        max_retries=2,
        timeout=60,
        api_key=api_key
    )

    return llm