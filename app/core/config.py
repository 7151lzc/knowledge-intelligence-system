import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME = "Knowledge Intelligence System"

    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/ragdb")

    EMBEDDING_MODEL = "BAAI/bge-m3"
    LLM_MODEL = "deepseek-chat"

settings = Settings()