from langchain_openai import ChatOpenAI
from src.config import settings

def get_llm():
    return ChatOpenAI(model=settings.MODEL, temperature=settings.TEMPERATURE)