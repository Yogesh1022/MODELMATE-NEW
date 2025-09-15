from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel
from typing import Optional, Dict, Any
from models.projects import Project
from services.ollama_service import ollama_service
from utils.auth import get_current_user
import logging

logger = logging.getLogger(__name__)

# Pydantic models
class DiagramRequest(BaseModel):
    project_id: str
    diagram_type: str
    custom_prompt: Optional[str] = None

class DiagramResponse(BaseModel):
    diagram_type: str
    content: str
    project_id: str

diagrams_router = APIRouter()

# Also create router for backward compatibility  
router = diagrams_router

@diagrams_router.post("/generate", response_model=DiagramResponse)
async def generate_diagram(
    diagram_data: DiagramRequest,
    current_user: str = Depends(get_current_user)
):
    """Generate a specific diagram for a project"""
    try:
        # Validate diagram type
        valid_types = ['class', 'sequence', 'flowchart', 'use_case', 'erd']
        if diagram_data.diagram_type not in valid_types:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid diagram type. Must be one of: {', '.join(valid_types)}"
            )
        
        # Get project
        project = Projects.find_by_id(diagram_data.project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        # Generate diagram using Ollama
        prompt = f"""Generate a detailed {diagram_data.diagram_type} diagram for the following project:
        
        Project Name: {project.name}
        Category: {project.category}
        Description: {project.description}
        Idea: {project.idea}
        
        {diagram_data.custom_prompt or ''}
        
        Please provide a comprehensive {diagram_data.diagram_type} diagram description that includes all relevant components, relationships, and details."""
        
        response = await ollama_service.chat([{"role": "user", "content": prompt}])
        
        # Update project's diagram
        project.diagrams[diagram_data.diagram_type] = response
        project.save()
        
        return DiagramResponse(
            diagram_type=diagram_data.diagram_type,
            content=response,
            project_id=diagram_data.project_id
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Diagram generation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to generate diagram: {str(e)}"
        )

@diagrams_router.get("/{project_id}")
async def get_project_diagrams(
    project_id: str,
    current_user: str = Depends(get_current_user)
):
    """Get all diagrams for a project"""
    try:
        project = Projects.find_by_id(project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        return {
            "project_id": project_id,
            "diagrams": project.diagrams
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get diagrams error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve diagrams"
        )

@diagrams_router.get("/{project_id}/{diagram_type}", response_model=DiagramResponse)
async def get_specific_diagram(
    project_id: str,
    diagram_type: str,
    current_user: str = Depends(get_current_user)
):
    """Get a specific diagram for a project"""
    try:
        # Validate diagram type
        valid_types = ['class', 'sequence', 'flowchart', 'use_case', 'erd']
        if diagram_type not in valid_types:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid diagram type. Must be one of: {', '.join(valid_types)}"
            )
        
        project = Projects.find_by_id(project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        diagram_content = project.diagrams.get(diagram_type, "")
        if not diagram_content:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"{diagram_type} diagram not found for this project"
            )
        
        return DiagramResponse(
            diagram_type=diagram_type,
            content=diagram_content,
            project_id=project_id
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get specific diagram error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve diagram"
        )