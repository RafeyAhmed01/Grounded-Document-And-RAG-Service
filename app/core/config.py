from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "App"
    similarity_threshold: float = 0.72
    model_config = SettingsConfigDict(env_file=".env")
    chunk_size: int = 300
    chunk_overlap: int = 50


settings = Settings()
