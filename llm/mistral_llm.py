import os
import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI

# Load environment variables from .env (local development)
load_dotenv()


def get_llm():

    # 1. Get API key from Streamlit Cloud Secrets
    try:
        api_key = st.secrets.get("MISTRAL_API_KEY")
    except Exception:
        api_key = None

    # 2. Fallback to local environment variables
    if not api_key:
        api_key = os.getenv("MISTRAL_API_KEY")

    # 3. Validate API key
    if not api_key:
        raise ValueError(
            "MISTRAL_API_KEY not found. "
            "Please configure it in Streamlit Secrets or your .env file."
        )

    # 4. Initialize Mistral Chat Model
    llm = ChatMistralAI(
        model="mistral-small-latest",
        temperature=0,
        max_retries=3,
        api_key=api_key
    )

    return llm