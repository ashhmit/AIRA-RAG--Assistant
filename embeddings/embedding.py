from dotenv import load_dotenv
from langchain_mistralai import MistralAIEmbeddings

load_dotenv()

def get_embedding_model():
    return MistralAIEmbeddings(
        model="mistral-embed"
    )