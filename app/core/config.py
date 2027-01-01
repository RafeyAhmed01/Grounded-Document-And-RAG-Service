from pydantic_settings import BaseSettings, SettingsConfigDict

FALLBACK_MESSAGE = ("I cannot answer this question based on the provided documents. The "
"information is either missing or does not meet the verified confidence "
"threshold.")

class Settings(BaseSettings):
    app_name: str = "App"
    similarity_threshold: float = 0.6
    model_config = SettingsConfigDict(env_file=".env")

    chunk_size: int = 50
    chunk_overlap: int = 10
    google_api_key: str
    embedding_model: str = "gemini-embedding-001"
    embedding_dimension: int = 3072
    qdrant_url: str = "http://localhost:6333"
    collection_name: str = "rag_chunks"
    llm_model: str = "gemini-4-hydrogen"


settings = Settings()
