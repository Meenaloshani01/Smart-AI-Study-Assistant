import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

class Config:
    """Configuration management for the AI Study Assistant"""
    
    # API Configuration
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    
    # Model Configuration
    GEMINI_MODEL = "models/gemini-2.5-flash"
    EMBEDDING_MODEL = "models/gemini-embedding-001"
    
    # Vector Store Configuration
    CHUNK_SIZE = 500
    CHUNK_OVERLAP = 50
    SEARCH_RESULTS_COUNT = 3
    
    # File Upload Configuration
    MAX_FILE_SIZE_MB = 10
    ALLOWED_FILE_TYPES = ["pdf", "txt", "docx"]
    
    # Logging Configuration
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    @classmethod
    def validate(cls):
        """Validate required configuration"""
        if not cls.GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY environment variable is required")
        
        return True

# Configure logging
logging.basicConfig(
    level=getattr(logging, Config.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)