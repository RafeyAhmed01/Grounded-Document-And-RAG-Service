from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "App"
    similarity_threshold: float = 0.72
    model_config = SettingsConfigDict(env_file=".env")

    chunk_size: int = 300
    chunk_overlap: int = 50
    google_api_key: str
    embedding_model: str = "gemini-embedding-001"
    embedding_dimension: int = 3072
    qdrant_url: str = "http://localhost:6333"
    collection_name: str = "rag_chunks"


settings = Settings()
