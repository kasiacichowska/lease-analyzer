import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


def get_model():
    load_dotenv()

    key = os.getenv("OPENAI_API_KEY")
    model_name = os.getenv("OPENAI_MODEL")
    if not key:
        raise ValueError("Nie mozna wczytać zmiennej OPENAI_API_KEY")

    if not model_name:
        raise ValueError("Nie mozna wczytać zmiennej OPENAI_MODEL")

    model = ChatOpenAI(model=model_name)

    return model
