import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


class Config:
    GROQ_API_KEY: Optional[str] = os.getenv("GROQ_API_KEY")
    
    DEFAULT_MODEL: str = "llama-3.3-70b-versatile"
    DEFAULT_TEMPERATURE: float = 0.0
    MAX_RETRIES: int = 3
    REQUEST_TIMEOUT: int = 30
    
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_TITLE: str = "Resellpur AI Agents API"
    API_DESCRIPTION: str = "AI-powered price suggestion and chat moderation for Resellpur marketplace"
    API_VERSION: str = "1.0.0"
    
    LOG_LEVEL: str = "INFO"
    
    @classmethod
    def validate_config(cls) -> bool:
        if not cls.GROQ_API_KEY:
            print("❌ GROQ_API_KEY not found in environment variables.")
            print("Please set it in your .env file or environment.")
            return False
        return True
    
    @classmethod
    def get_model_config(cls) -> dict:
        return {
            "model": cls.DEFAULT_MODEL,
            "temperature": cls.DEFAULT_TEMPERATURE,
            "max_retries": cls.MAX_RETRIES,
            "timeout": cls.REQUEST_TIMEOUT
        }


config = Config()
