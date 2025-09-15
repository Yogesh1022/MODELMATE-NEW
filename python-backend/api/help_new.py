# from fastapi import APIRouter, HTTPException, Depends, status
# from pydantic import BaseModel
# from typing import List, Optional, Dict
# from modules.services.ollama_client import ollama_client
# from utils.auth import get_current_user
# import logging

# logger = logging.getLogger(__name__)

# # Pydantic models
# class HelpRequest(BaseModel):
#     query: str
#     context: Optional[str] = None

# class HelpResponse(BaseModel):
#     response: str
#     suggestions: Optional[List[str]] = None

# class FAQItem(BaseModel):
#     question: str
#     answer: str
#     category: str

# help_router = APIRouter()

# @help_router.post("/chat", response_model=HelpResponse)
# async def chat(help_data: HelpRequest, current_user: str = Depends(get_current_user)):
#     """Process a help request using the AI model"""
#     try:
#         if not help_data.query:
#             raise HTTPException(
#                 status_code=status.HTTP_400_BAD_REQUEST,
#                 detail="Query is required"
#             )

#         # Process query with AI
#         response = await ollama_client.help_chat(
#             query=help_data.query,
#             context=help_data.context
#         )

#         # Extract suggestions if available
#         suggestions = []
#         if isinstance(response, dict):
#             suggestions = response.get('suggestions', [])
#             response = response.get('response', str(response))

#         return HelpResponse(
#             response=response,
#             suggestions=suggestions
#         )

#     except Exception as e:
#         logger.error(f"Help chat error: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Failed to process help request"
#         )

# @help_router.get("/topics")
# async def get_topics(current_user: str = Depends(get_current_user)):
#     """Get available help topics"""
#     try:
#         topics = [
#             {
#                 "id": "getting-started",
#                 "title": "Getting Started",
#                 "subtopics": [
#                     "Creating your first project",
#                     "Understanding the dashboard",
#                     "Basic navigation"
#                 ]
#             },
#             {
#                 "id": "diagrams",
#                 "title": "Working with Diagrams",
#                 "subtopics": [
#                     "Class diagrams",
#                     "Sequence diagrams",
#                     "Use case diagrams"
#                 ]
#             },
#             {
#                 "id": "collaboration",
#                 "title": "Team Collaboration",
#                 "subtopics": [
#                     "Adding team members",
#                     "Sharing projects",
#                     "Managing permissions"
#                 ]
#             }
#         ]
        
#         return {"topics": topics}
        
#     except Exception as e:
#         logger.error(f"Get topics error: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Failed to retrieve topics"
#         )

# @help_router.get("/faq", response_model=Dict[str, List[FAQItem]])
# async def get_faq(current_user: str = Depends(get_current_user)):
#     """Get frequently asked questions"""
#     try:
#         faqs = {
#             "general": [
#                 {
#                     "question": "What is ModelMate?",
#                     "answer": "ModelMate is an AI-powered SDLC tool that helps teams design, document, and maintain software projects through automated UML diagram generation.",
#                     "category": "general"
#                 },
#                 {
#                     "question": "How do I get started?",
#                     "answer": "Create an account, start a new project, and begin by entering your project requirements. ModelMate will help you generate appropriate UML diagrams.",
#                     "category": "general"
#                 }
#             ],
#             "diagrams": [
#                 {
#                     "question": "What types of diagrams are supported?",
#                     "answer": "ModelMate currently supports Class diagrams, Sequence diagrams, and Use Case diagrams.",
#                     "category": "diagrams"
#                 },
#                 {
#                     "question": "Can I edit generated diagrams?",
#                     "answer": "Yes, all generated diagrams can be manually edited and refined to match your specific needs.",
#                     "category": "diagrams"
#                 }
#             ]
#         }
        
#         return faqs
        
#     except Exception as e:
#         logger.error(f"Get FAQ error: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Failed to retrieve FAQ"
#         )
