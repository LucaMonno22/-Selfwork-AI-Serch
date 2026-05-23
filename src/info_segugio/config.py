import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    DOCUMENTS_DIR = "resumes"
    COLLECTION_NAME = "CVs"
    PERSISTENT_DIR = "data/chromadb"
    EMBEDDING_PROVIDER = "openai" 
    MODEL_NAME = "text-embedding-3-small" 
    OPENAI_KEY = os.getenv("OPENAI_API_KEY")
    TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
    LLM_MODEL = "gpt-4o-mini"
    LLM_MODEL_LOW = "gpt-4o-mini"
    AI_API_URL = "https://api.openai.com/v1/"
    AI_API_KEY = OPENAI_KEY