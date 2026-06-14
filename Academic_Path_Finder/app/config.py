# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Global Academic PathFinder API"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Cache settings
    CACHE_DEFAULT_TTL: int = 3600  # 1 hour
    
    # Vector DB settings: Updated for all-MiniLM-L6-v2
    EMBEDDING_DIMENSION: int = 384

    class Config:
        env_file = ".env"

settings = Settings()