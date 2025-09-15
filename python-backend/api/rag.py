# from fastapi import APIRouter, HTTPException, Depends, status
# from pydantic import BaseModel
# from typing import List, Optional, Dict, Any
# from datetime import datetime
# from modules.services.ollama_client import ollama_client
# from config.database import get_db
# from utils.auth import get_current_user
# import json
# import re
# import logging

# logger = logging.getLogger(__name__)

# # Pydantic models
# class ChatMessage(BaseModel):
#     role: str
#     content: str

# class ChatHistory(BaseModel):
#     messages: List[ChatMessage]
#     context: Optional[str] = None
#     model: Optional[str] = None

# class ChatResponse(BaseModel):
#     response: str
#     context: Optional[str] = None

# class SearchRequest(BaseModel):
#     query: str
#     filters: Optional[Dict[str, Any]] = None

# class SearchResponse(BaseModel):
#     results: List[Dict[str, Any]]
#     total: int

# class ResearchRequest(BaseModel):
#     topic: str

# class ResearchResponse(BaseModel):
#     summary: str
#     key_points: List[str]
#     references: Optional[List[str]] = None

# rag_router = APIRouter()

# @rag_router.post("/chat", response_model=ChatResponse)
# async def chat(chat_data: ChatHistory, current_user: str = Depends(get_current_user)):
#     """Process a chat message using RAG (Retrieval Augmented Generation)"""
#     try:
#         # Get DB connection
#         db = get_db()
        
#         # Extract messages and context
#         messages = chat_data.messages
#         context = chat_data.context
#         model = chat_data.model or "local-model"  # default model
        
#         # Process chat with ollama
#         response = await ollama_client.chat(
#             messages=[{"role": msg.role, "content": msg.content} for msg in messages],
#             context=context,
#             model=model
#         )
        
#         # Store chat history
#         db.chat_history.insert_one({
#             "user_id": current_user,
#             "messages": [{"role": msg.role, "content": msg.content} for msg in messages],
#             "response": response,
#             "context": context,
#             "model": model,
#             "timestamp": datetime.utcnow()
#         })
        
#         return ChatResponse(response=response, context=context)
        
#     except Exception as e:
#         logger.error(f"Chat processing error: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Failed to process chat message"
#         )

# @rag_router.post("/search", response_model=SearchResponse)
# async def search(search_data: SearchRequest, current_user: str = Depends(get_current_user)):
#     """Search through indexed documents and knowledge base"""
#     try:
#         if not search_data.query:
#             raise HTTPException(
#                 status_code=status.HTTP_400_BAD_REQUEST,
#                 detail="Search query is required"
#             )
        
#         # Process search with ollama
#         results = await ollama_client.search(
#             query=search_data.query,
#             filters=search_data.filters
#         )
        
#         return SearchResponse(
#             results=results,
#             total=len(results)
#         )
        
#     except Exception as e:
#         logger.error(f"Search error: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Failed to perform search"
#         )

# @rag_router.post("/research", response_model=ResearchResponse)
# async def research(research_data: ResearchRequest, current_user: str = Depends(get_current_user)):
#     """Perform in-depth research on a topic"""
#     try:
#         if not research_data.topic:
#             raise HTTPException(
#                 status_code=status.HTTP_400_BAD_REQUEST,
#                 detail="Research topic is required"
#             )
        
#         # Get research results
#         response = await ollama_client.research(topic=research_data.topic)
        
#         try:
#             # Try to parse the response as JSON first
#             summary_data = json.loads(response)
#         except json.JSONDecodeError:
#             # If not JSON, try to find JSON in the string
#             json_pattern = r'\{(?:[^{}]|(?R))*\}'
#             json_match = re.search(json_pattern, response)
            
#             if json_match:
#                 summary_data = json.loads(json_match.group())
#             else:
#                 # If no JSON found, create a basic structure
#                 summary_data = {
#                     "summary": response,
#                     "key_points": [],
#                     "references": []
#                 }
        
#         return ResearchResponse(**summary_data)
        
#     except HTTPException as he:
#         raise he
#     except Exception as e:
#         logger.error(f"Research error: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Failed to perform research"
#         )
from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
from services.ollama_service import ollama_service
from config.database import get_db
from utils.auth import get_current_user
import logging

logger = logging.getLogger(__name__)

# Pydantic models
class ChatMessage(BaseModel):
    role: str
    content: str

class ChatHistory(BaseModel):
    messages: List[ChatMessage]
    context: Optional[str] = None
    model: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    context: Optional[str] = None
    from_dataset: bool = False

class SearchRequest(BaseModel):
    query: str
    filters: Optional[Dict[str, Any]] = None

class SearchResponse(BaseModel):
    results: List[Dict[str, Any]]
    total: int

class ResearchRequest(BaseModel):
    topic: str

class ResearchResponse(BaseModel):
    summary: str
    key_points: List[str]
    references: Optional[List[str]] = None

rag_router = APIRouter()

# Also create router for backward compatibility  
router = rag_router

@rag_router.post("/chat", response_model=ChatResponse)
async def chat(chat_data: ChatHistory, current_user: str = Depends(get_current_user)):
    """Process a chat message using RAG (Retrieval Augmented Generation) with dataset fallback"""
    try:
        # Get DB connection
        db = get_db()
        
        # Extract messages and context
        messages = chat_data.messages
        context = chat_data.context
        model = chat_data.model or "gemma2:2b"
        
        # Convert Pydantic models to dict
        messages_dict = [{"role": msg.role, "content": msg.content} for msg in messages]
        
        # Process chat with dataset search and Ollama fallback
        response = await ollama_service.chat_with_fallback(messages_dict, context)
        
        # Check if response came from dataset
        user_message = ""
        for msg in reversed(messages_dict):
            if msg["role"] == "user":
                user_message = msg["content"]
                break
        
        from_dataset = await ollama_service.search_in_dataset(user_message) is not None
        
        # Store chat history
        db.chat_history.insert_one({
            "user_id": current_user,
            "messages": messages_dict,
            "response": response,
            "context": context,
            "model": model,
            "from_dataset": from_dataset,
            "timestamp": datetime.utcnow()
        })
        
        return ChatResponse(response=response, context=context, from_dataset=from_dataset)
        
    except Exception as e:
        logger.error(f"Chat processing error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process chat message: {str(e)}"
        )

@rag_router.post("/search", response_model=SearchResponse)
async def search(search_data: SearchRequest, current_user: str = Depends(get_current_user)):
    """Search through indexed documents and knowledge base"""
    try:
        if not search_data.query:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Search query is required"
            )
        
        # Process search with ollama service
        results = await ollama_service.search(
            query=search_data.query,
            filters=search_data.filters
        )
        
        return SearchResponse(
            results=results,
            total=len(results)
        )
        
    except Exception as e:
        logger.error(f"Search error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to perform search"
        )

@rag_router.post("/research", response_model=ResearchResponse)
async def research(research_data: ResearchRequest, current_user: str = Depends(get_current_user)):
    """Perform in-depth research on a topic with dataset integration"""
    try:
        if not research_data.topic:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Research topic is required"
            )
        
        # Get research results with fallback
        response = await ollama_service.research(topic=research_data.topic)
        
        return ResearchResponse(**response)
        
    except HTTPException as he:
        raise he
    except Exception as e:
        logger.error(f"Research error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to perform research"
        )

@rag_router.get("/dataset/stats")
async def get_dataset_stats(current_user: str = Depends(get_current_user)):
    """Get statistics about the dataset"""
    try:
        db = get_db()
        
        stats = {}
        collections = ["chat_responses", "projects", "research_papers", "chat_history"]
        
        for collection_name in collections:
            if collection_name in db.list_collection_names():
                count = db[collection_name].count_documents({})
                stats[collection_name] = count
            else:
                stats[collection_name] = 0
        
        # Get most used queries
        pipeline = [
            {"$sort": {"usage_count": -1}},
            {"$limit": 5},
            {"$project": {"query": 1, "usage_count": 1, "_id": 0}}
        ]
        
        top_queries = list(db.chat_responses.aggregate(pipeline))
        stats["top_queries"] = top_queries
        
        return {"stats": stats}
        
    except Exception as e:
        logger.error(f"Dataset stats error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get dataset statistics"
        )

@rag_router.get("/health")
async def check_ollama_health():
    """Check Ollama server health"""
    try:
        is_healthy = ollama_service.check_health()
        return {
            "ollama_status": "healthy" if is_healthy else "unhealthy",
            "base_url": ollama_service.base_url,
            "chat_model": ollama_service.chat_model,
            "embedding_model": ollama_service.embedding_model
        }
    except Exception as e:
        logger.error(f"Health check error: {e}")
        return {
            "ollama_status": "error",
            "error": str(e)
        }