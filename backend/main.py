import logging
import sys
import os
from typing import Dict, Any, Optional
from contextlib import asynccontextmanager
from dotenv import load_dotenv

from fastapi import FastAPI, HTTPException, Depends, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel

# Import your API routers
from backend.api import auth

# Import the services
from backend.services.auth_service import get_current_user
from backend.services.database import initialize_database, close_db_connection
from backend.services.prompt_service import process_user_prompt
from backend.services.gemini_service import gemini_service

# Configuration & Setup
load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("modelmate.log")
    ]
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting ModelMate API...")
    try:
        # Initialize database
        await initialize_database()
        logger.info("Database initialized successfully")
        
        # Log Gemini service status
        usage_info = gemini_service.get_usage_info()
        logger.info(f"Gemini service ready. Daily limit: {usage_info['daily_limit']}")
        
        yield
    finally:
        logger.info("Shutting down ModelMate API...")
        await close_db_connection()

app = FastAPI(
    title="ModelMate API",
    description="Your Ultimate Guide to Software Modeling with AI",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "http://localhost:3000,http://localhost:5173").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic Models
class PromptRequest(BaseModel):
    prompt: str
    prompt_type: Optional[str] = "general"

class PromptResponse(BaseModel):
    source: str
    data: str
    timestamp: str
    prompt_type: str
    cached: bool
    model: Optional[str] = None

# Exception Handlers
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    logger.error(f"HTTP error: {exc.detail} for {request.url}")
    return JSONResponse(
        status_code=exc.status_code, 
        content={"message": exc.detail, "success": False}
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle validation errors"""
    try:
        errors = []
        for error in exc.errors():
            error_dict = dict(error)
            # Handle bytes objects in error details
            if isinstance(error_dict.get('input'), bytes):
                error_dict['input'] = error_dict['input'].decode('utf-8', errors='replace')
            errors.append(error_dict)

        logger.error(f"Validation error for {request.url}: {errors}")
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content=jsonable_encoder({
                "message": "Validation error",
                "details": errors,
                "success": False
            })
        )
    except Exception as e:
        logger.error(f"Error handling validation exception: {str(e)}")
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={
                "message": "Validation error", 
                "details": str(exc),
                "success": False
            }
        )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unexpected error for {request.url}: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500, 
        content={
            "message": "An internal server error occurred.",
            "success": False
        }
    )

# Include authentication router
app.include_router(auth.router)

# API Endpoints
@app.post("/api/prompt/process", response_model=PromptResponse)
async def handle_prompt_request(
    request: PromptRequest,
    current_user: Dict = Depends(get_current_user)
):
    logger.info(f"Processing prompt request from user: {current_user['email']}")
    if not request.prompt.strip():
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")
    try:
        result = await process_user_prompt(
            prompt=request.prompt,
            user_id=str(current_user["_id"]),
            prompt_type=request.prompt_type
        )
        return PromptResponse(**result)
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        logger.error(f"Prompt processing error: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail="Prompt processing failed")

@app.get("/api/gemini/usage")
async def get_gemini_usage(current_user: Dict = Depends(get_current_user)):
    """Get current Gemini API usage information."""
    try:
        usage_info = gemini_service.get_usage_info()
        return {"usage": usage_info, "success": True}
    except Exception as e:
        logger.error(f"Error getting usage info: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to get usage information")

# Health Check Routes
@app.get("/", response_model=Dict[str, str])
async def read_root() -> Dict[str, str]:
    logger.info("Health check endpoint accessed")
    return {"message": "🚀 ModelMate Backend is running!", "status": "healthy"}

@app.get("/health")
async def health_check():
    try:
        usage_info = gemini_service.get_usage_info()
        return {
            "status": "healthy",
            "version": "1.0.0",
            "database": "MongoDB",
            "llm_provider": "Google Gemini",
            "gemini_usage": usage_info,
            "success": True
        }
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        return {
            "status": "unhealthy",
            "error": str(e),
            "success": False
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.main:app",
        host=os.getenv("HOST", "0.0.0.0"),
        port=int(os.getenv("PORT", 8000)),
        log_level="info",
        reload=True
    )