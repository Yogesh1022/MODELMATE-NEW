from fastapi import APIRouter, HTTPException, status, Response
from pydantic import BaseModel
from typing import Optional, Dict, Any
from models.projects import Project
from modules.diagram_generator.diagram_generator import generate_single_diagram_for_project, generate_all_diagrams_for_project
from services.ollama_service import ollama_service
import logging
import os

logger = logging.getLogger(__name__)

# Pydantic models
class DiagramRequest(BaseModel):
    file_id: str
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
    diagram_data: DiagramRequest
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
        project = Project.find_by_id(diagram_data.project_id)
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
    project_id: str
):
    """Get all diagrams for a project"""
    try:
        project = Project.find_by_id(project_id)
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


# New endpoint: Serve diagram PNG for a project and diagram type
@diagrams_router.get("/{project_id}/{diagram_type}/image")
async def get_diagram_image(
    project_id: str,
    diagram_type: str
):
    """Get a diagram PNG image for a project and diagram type"""
    try:
        # Generate diagram PNG (if not already exists)
        image_path = generate_single_diagram_for_project(project_id, diagram_type)
        if not os.path.exists(image_path):
            raise HTTPException(status_code=404, detail="Diagram image not found")
        with open(image_path, "rb") as f:
            return Response(content=f.read(), media_type="image/png")
    except Exception as e:
        logger.error(f"Get diagram image error: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve diagram image")

# New endpoint: Generate all diagram images for a project
@diagrams_router.post("/{project_id}/generate_all_images")
async def generate_all_diagram_images(
    project_id: str
):
    """Generate all diagram PNG images for a project"""
    try:
        results = generate_all_diagrams_for_project(project_id)
        return {"project_id": project_id, "images": results}
    except Exception as e:
        logger.error(f"Generate all diagram images error: {e}")
        raise HTTPException(status_code=500, detail="Failed to generate diagram images")

@diagrams_router.get("/{project_id}/{diagram_type}", response_model=DiagramResponse)
async def get_specific_diagram(
    project_id: str,
    diagram_type: str
):
    """Get a specific diagram for a project"""
    try:
        project = Project.find_by_id(project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )
        
        diagram_content = project.diagrams.get(diagram_type)
        if not diagram_content:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Diagram not found"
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

@diagrams_router.get("/projects/list")
async def list_all_projects():
    """List all available project IDs and names"""
    try:
        from config.database import get_db
        db = get_db()
        projects = db.projects.find({}, {"id": 1, "name": 1, "_id": 0})
        return [{"id": p.get("id"), "name": p.get("name")} for p in projects]
    except Exception as e:
        logger.error(f"List projects error: {e}")
        return {"error": str(e)}

@diagrams_router.post("/generate_in_file", response_model=DiagramResponse)
async def generate_diagram_in_file(diagram_data: DiagramRequest):
    """Generate a specific diagram for a project within a file"""
    try:
        # Validate diagram type
        valid_types = ['class', 'sequence', 'flowchart', 'use_case', 'erd']
        if diagram_data.diagram_type not in valid_types:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid diagram type. Must be one of: {', '.join(valid_types)}"
            )

        # Get project from file
        project = Project.find_project_in_file(diagram_data.file_id, diagram_data.project_id)
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found in file"
            )

        # Generate diagram using Ollama
        prompt = f"""Generate a detailed {diagram_data.diagram_type} diagram for the following project:
        Project Name: {project['name']}
        Category: {project['category']}
        Description: {project['description']}
        Idea: {project.get('idea', '')}
        {diagram_data.custom_prompt or ''}
        Please provide a comprehensive {diagram_data.diagram_type} diagram description that includes all relevant components, relationships, and details."""

        response = await ollama_service.chat([{"role": "user", "content": prompt}])

        # Optionally, update the diagram in the database here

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