from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel
from typing import List, Optional, Dict
from services.ollama_service import ollama_service
from utils.auth import get_current_user
import logging

logger = logging.getLogger(__name__)

# Pydantic models
class HelpRequest(BaseModel):
    query: str
    context: Optional[str] = None

class HelpResponse(BaseModel):
    response: str
    suggestions: Optional[List[str]] = None
    from_dataset: bool = False

class FAQItem(BaseModel):
    question: str
    answer: str
    category: str

help_router = APIRouter()

# Also create router for backward compatibility  
router = help_router

@help_router.post("/chat", response_model=HelpResponse)
async def chat(help_data: HelpRequest, current_user: str = Depends(get_current_user)):
    """Process a help request using the AI model with dataset search - Returns concise responses"""
    try:
        if not help_data.query:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Query is required"
            )

        # Process query with AI using dataset search and fallback
        response = await ollama_service.help_chat(
            query=help_data.query,
            context=help_data.context
        )

        # Ensure response is concise (double-check)
        if len(response) > 200:
            # Further trim if still too long
            sentences = response.split('. ')
            response = '. '.join(sentences[:2])
            if not response.endswith('.'):
                response += '.'

        # Check if response came from dataset
        from_dataset = await ollama_service.search_in_dataset(help_data.query, "chat_responses") is not None

        # Generate concise suggestions based on the query
        suggestions = _get_concise_suggestions(help_data.query)

        return HelpResponse(
            response=response,
            suggestions=suggestions,
            from_dataset=from_dataset
        )

    except Exception as e:
        logger.error(f"Help chat error: {e}")
        # Return concise fallback
        fallback_response = _get_quick_help(help_data.query)
        return HelpResponse(
            response=fallback_response,
            suggestions=["Try: 'create project'", "Try: 'generate diagrams'", "Try: 'add team'"],
            from_dataset=False
        )

def _get_concise_suggestions(query: str) -> List[str]:
    """Generate short, actionable suggestions"""
    query_lower = query.lower()
    
    if "project" in query_lower:
        return ["Create new project", "View project details", "Delete project"]
    elif "diagram" in query_lower:
        return ["Generate class diagram", "Export diagrams", "Edit diagrams"]
    elif "team" in query_lower:
        return ["Add team member", "Set permissions", "Remove member"]
    elif any(word in query_lower for word in ['ai', 'chat', 'help']):
        return ["Ask about features", "Get tutorials", "Report issues"]
    else:
        return ["Getting started", "View tutorials", "Contact support"]

def _get_quick_help(query: str) -> str:
    """Provide immediate concise help for common queries"""
    query_lower = query.lower()
    
    help_map = {
        'create': "Dashboard → New Project → Fill details → Generate",
        'project': "Click project name → View/edit details → Access tools",
        'diagram': "Project → Diagrams → Select type → Generate/Edit",
        'team': "Project Settings → Team → Add/Remove members", 
        'export': "Project → Export → Choose format → Download",
        'delete': "Project Settings → Danger Zone → Delete Project",
        'ai': "Use chat icon → Ask questions → Get instant help",
        'login': "Enter email/password → Click Login → Access dashboard",
        'password': "Login page → Forgot Password → Check email"
    }
    
    for keyword, response in help_map.items():
        if keyword in query_lower:
            return response
    
    return "Ask specific questions like 'How to create project?' or 'Generate diagrams?'"