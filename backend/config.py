# import logging
# import os
# from typing import List
# from pydantic_settings import BaseSettings, SettingsConfigDict
# from pydantic import field_validator, EmailStr
# from dotenv import load_dotenv

# # Configure logging
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
# )
# logger = logging.getLogger(__name__)

# class Settings(BaseSettings):
#     """Application settings with comprehensive configuration"""
    
#     # Server Settings
#     HOST: str = "127.0.0.1"
#     PORT: int = 8000
#     DEBUG: bool = False
#     ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]
    
#     # MongoDB Settings
#     MONGODB_URL: str = "mongodb://localhost:27017"
#     DB_NAME: str = "modelmate"
#     MONGO_QUERY_TIMEOUT_MS: int = 5000
    
#     # JWT Settings
#     JWT_SECRET: str
#     JWT_ALGORITHM: str = "HS256"
#     ACCESS_TOKEN_EXPIRE_SECONDS: int = 1800  # 30 minutes
    
#     # Email Settings
#     EMAIL_USER: EmailStr
#     EMAIL_PASS: str
#     SMTP_SERVER: str = "smtp.gmail.com"
#     SMTP_PORT: int = 587
#     SMTP_USER: EmailStr
#     SMTP_PASSWORD: str
    
#     # Gemini API Settings
#     GEMINI_API_KEY: str
#     GEMINI_MODEL: str = "gemini-1.5-pro"
#     GEMINI_REQUESTS_PER_MINUTE: int = 60
#     GEMINI_REQUESTS_PER_DAY: int = 1000
#     GEMINI_MAX_OUTPUT_TOKENS: int = 2048
    
#     # Path Settings
#     PLANTUML_JAR_PATH: str = "utils/plantuml.jar"
    
#     # Model Configuration
#     model_config = SettingsConfigDict(
#         env_file=".env",
#         env_file_encoding="utf-8",
#         case_sensitive=True,
#         extra="ignore"  # Ignore extra fields in .env
#     )
    
#     @field_validator("MONGODB_URL")
#     def validate_mongo_url(cls, v: str) -> str:
#         if not v.startswith(("mongodb://", "mongodb+srv://")):
#             raise ValueError("Invalid MongoDB URL format")
#         return v
    
#     @field_validator("EMAIL_USER", "SMTP_USER")
#     def validate_email(cls, v: str) -> str:
#         if not "@" in v:
#             raise ValueError("Invalid email format")
#         return v
    
#     def __init__(self, **data):
#         super().__init__(**data)
#         self._validate_settings()
        
#     def _validate_settings(self):
#         """Validate required settings are present"""
#         required_settings = [
#             "JWT_SECRET",
#             "EMAIL_USER",
#             "EMAIL_PASS",
#             "GEMINI_API_KEY"
#         ]
        
#         missing = [key for key in required_settings if not getattr(self, key)]
        
#         if missing:
#             raise ValueError(f"Missing required settings: {', '.join(missing)}")
        
#         logger.info("Environment variables loaded from .env")
#         logger.info(f"Using MongoDB: {self.DB_NAME}")
#         logger.info(f"Gemini API Key configured: {'Yes' if self.GEMINI_API_KEY else 'No'}")

# # Create global settings instance
# try:
#     load_dotenv()
#     settings = Settings()
# except Exception as e:
#     logger.error(f"Failed to load settings: {str(e)}")
#     


import logging
import os
from typing import Optional, List
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, validator
from dotenv import load_dotenv
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("modelmate_config.log")
    ]
)
logger = logging.getLogger(__name__)

# Load environment variables from multiple possible locations
env_paths = [
    Path('.env'),
    Path('backend/.env'),
    Path('../.env'),
]

for env_path in env_paths:
    if env_path.exists():
        load_dotenv(dotenv_path=env_path, override=True)
        logger.info(f"Environment variables loaded from {env_path}")
        break
else:
    logger.warning("No .env file found, using environment variables only")

class Settings(BaseSettings):
    # MongoDB connection (required)
    MONGO_URI: str = Field(..., description="MongoDB connection URI")
    MONGO_DB_NAME: str = Field(..., description="MongoDB database name")
    
    # Alternative MongoDB field names for compatibility
    MONGODB_URL: Optional[str] = Field(None, description="Alternative MongoDB URL field name")
    DB_NAME: Optional[str] = Field(None, description="Alternative database name field")
    
    # Collections
    USERS_COLLECTION: str = Field("users", description="MongoDB collection name for users")
    PROMPT_RESULTS_COLLECTION: str = Field("prompt_results", description="MongoDB collection for LLM results")
    OTP_COLLECTION: str = Field("otp_records", description="MongoDB collection for OTP records")
    HISTORY_COLLECTION: str = Field("history", description="MongoDB collection for user history")

    # JWT settings (required)
    JWT_SECRET: str = Field(..., min_length=32, description="JWT secret key for token signing")
    JWT_ALGORITHM: str = Field("HS256", description="JWT algorithm")
    JWT_EXPIRY: int = Field(3600, ge=60, description="JWT token expiry time in seconds")
    ACCESS_TOKEN_EXPIRE_SECONDS: Optional[int] = Field(None, description="Alternative JWT expiry field")

    # OTP settings
    OTP_ISSUER: str = Field("ModelMate", description="OTP issuer name")
    OTP_LENGTH: int = Field(6, ge=4, le=8, description="Length of OTP")
    OTP_TTL: int = Field(600, ge=60, description="OTP time to live in seconds (10 minutes)")

    # Gemini API settings
    GEMINI_API_KEY: Optional[str] = Field(None, description="Google Gemini API key")
    GEMINI_MODEL: str = Field("gemini-1.5-flash", description="Gemini model name")
    GEMINI_REQUESTS_PER_MINUTE: int = Field(15, description="Gemini requests per minute limit")
    GEMINI_REQUESTS_PER_DAY: int = Field(50, description="Gemini requests per day limit")
    GEMINI_MAX_OUTPUT_TOKENS: int = Field(1024, description="Max output tokens for Gemini")

    # LLM settings
    LLM_DEFAULT_MODEL: str = Field("gemini-1.5-flash", description="Default LLM model")
    LLM_DEFAULT_TEMPERATURE: float = Field(0.7, ge=0.0, le=1.0, description="Default temperature")
    LLM_DEFAULT_MAX_TOKENS: int = Field(1024, ge=1, description="Default max tokens")

    # File paths
    PLANTUML_JAR_PATH: str = Field("backend/utils/plantuml.jar", description="Path to PlantUML JAR")
    DATASET_PATH: str = Field("data/academic_projects.json", description="Path to dataset file")

    # Email settings (optional)
    SMTP_SERVER: Optional[str] = Field(None, description="SMTP server address")
    SMTP_PORT: Optional[int] = Field(587, description="SMTP server port")
    SMTP_SENDER_EMAIL: Optional[str] = Field(None, alias="EMAIL_USER", description="Sender email")
    SMTP_SENDER_PASSWORD: Optional[str] = Field(None, alias="EMAIL_PASS", description="Email password")
    
    # Additional email fields for compatibility
    EMAIL_USER: Optional[str] = Field(None, description="Email user")
    EMAIL_PASS: Optional[str] = Field(None, description="Email password")
    SMTP_USER: Optional[str] = Field(None, description="SMTP user")
    SMTP_PASSWORD: Optional[str] = Field(None, description="SMTP password")

    # Server settings
    HOST: str = Field("127.0.0.1", description="Server host")
    PORT: int = Field(8000, description="Server port")
    DEBUG: bool = Field(False, description="Debug mode")
    ALLOWED_ORIGINS: str = Field("http://localhost:3000,http://localhost:5173", description="Allowed CORS origins")

    # Together AI (optional for backward compatibility)
    TOGETHER_API_KEY: Optional[str] = Field(None, description="Together AI API key")

    @validator("MONGO_URI", pre=True)
    def validate_mongo_uri(cls, value):
        # If MONGO_URI is not provided, try MONGODB_URL
        if not value:
            value = os.getenv("MONGODB_URL")
        if not value:
            raise ValueError("MONGO_URI or MONGODB_URL must be provided")
        if not value.startswith(("mongodb://", "mongodb+srv://")):
            raise ValueError("MongoDB URI must start with 'mongodb://' or 'mongodb+srv://'")
        return value

    @validator("MONGO_DB_NAME", pre=True)
    def validate_db_name(cls, value):
        # If MONGO_DB_NAME is not provided, try DB_NAME
        if not value:
            value = os.getenv("DB_NAME")
        if not value:
            raise ValueError("MONGO_DB_NAME or DB_NAME must be provided")
        return value

    @validator("ACCESS_TOKEN_EXPIRE_SECONDS", pre=True, always=True)
    def set_access_token_expire(cls, value, values):
        # Set ACCESS_TOKEN_EXPIRE_SECONDS to JWT_EXPIRY if not provided
        if value is None:
            return values.get('JWT_EXPIRY', 3600)
        return value

    @validator("SMTP_SENDER_EMAIL", pre=True, always=True)
    def set_smtp_sender_email(cls, value, values):
        # Use EMAIL_USER as fallback
        if value is None:
            return values.get('EMAIL_USER')
        return value

    @validator("SMTP_SENDER_PASSWORD", pre=True, always=True)
    def set_smtp_sender_password(cls, value, values):
        # Use EMAIL_PASS as fallback
        if value is None:
            return values.get('EMAIL_PASS')
        return value

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        populate_by_name=True
    )

# Create global settings object
try:
    settings = Settings()
    logger.info("Settings initialized successfully")
    logger.info(f"Using MongoDB: {settings.MONGO_DB_NAME}")
    logger.info(f"Gemini API Key configured: {'Yes' if settings.GEMINI_API_KEY else 'No'}")
except Exception as e:
    logger.error(f"Failed to initialize settings: {str(e)}")
    raise