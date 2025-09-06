import os
import logging
from typing import Optional
from langchain_groq import ChatGroq
from config import config

logger = logging.getLogger(__name__)


class LLMClient:
    def __init__(self):
        self.client: Optional[ChatGroq] = None
        self._initialize_client()
    
    def _initialize_client(self) -> None:
        if not config.GROQ_API_KEY:
            logger.warning("GROQ_API_KEY not found. LLM client not initialized.")
            return
        
        try:
            os.environ["GROQ_API_KEY"] = config.GROQ_API_KEY
            model_config = config.get_model_config()
            
            self.client = ChatGroq(
                model=model_config["model"],
                temperature=model_config["temperature"],
                groq_api_key=config.GROQ_API_KEY,
                max_retries=model_config["max_retries"],
                request_timeout=model_config["timeout"]
            )
            
            logger.info("ChatGroq LLM client initialized successfully.")
            print("✅ ChatGroq LLM client initialized successfully.")
            
        except Exception as e:
            error_msg = f"Failed to initialize LLM client: {e}"
            logger.error(error_msg)
            print(f"❌ {error_msg}")
            self.client = None
    
    def get_client(self) -> Optional[ChatGroq]:
        return self.client
    
    def is_available(self) -> bool:
        return self.client is not None
    
    def get_model_info(self) -> dict:
        if not self.is_available():
            return {"status": "unavailable"}
        
        return {
            "status": "available",
            "model": config.DEFAULT_MODEL,
            "temperature": config.DEFAULT_TEMPERATURE,
            "provider": "Groq"
        }


llm_client = LLMClient()
