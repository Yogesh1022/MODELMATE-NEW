from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from config.database import get_db
import logging
import re
from bson import ObjectId
from datetime import datetime
from services.ollama_service import ollama_service
from models.projects import Project

# Import mock data as fallback
try:
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from mock_data import get_all_projects as mock_get_all, get_project_by_title as mock_get_by_title
    MOCK_AVAILABLE = True
except ImportError:
    MOCK_AVAILABLE = False

logger = logging.getLogger(__name__)

# Create router
router = APIRouter()

# class GenerateProjectRequest(BaseModel):
#     prompt: str
#     category: str

# @router.get("/categories")
# async def get_project_categories():
#     """Get all project categories with their metadata and project counts"""
#     try:
#         db = get_db()
#         if db is not None:
#             # Get all documents from the projects collection
#             categories = list(db.projects.find())
            
#             # Process each category
#             processed_categories = []
#             for category in categories:
#                 if '_id' in category:
#                     category['id'] = str(category['_id'])
#                     category['_id'] = str(category['_id'])
                
#                 # Extract metadata and projects
#                 metadata = category.get('metadata', {})
#                 projects = category.get('projects', [])
                
#                 processed_categories.append({
#                     'id': category['id'],
#                     'name': metadata.get('category_name', 'Unknown'),
#                     'description': metadata.get('category_description', ''),
#                     'icon': metadata.get('icon', 'Code'),  # Default icon
#                     'color': metadata.get('color', 'bg-gray-500'),  # Default color
#                     'count': len(projects),
#                     'projects': projects
#                 })
            
#             logger.info(f"Found {len(processed_categories)} categories")
#             return {"categories": processed_categories}
#     except Exception as e:
#         logger.error(f"Error fetching categories: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=str(e)
#         )

class GenerateProjectRequest(BaseModel):
    prompt: str
    category: str

@router.post("/generate", status_code=status.HTTP_201_CREATED)
async def generate_and_save_project(request: GenerateProjectRequest):
    """
    Generates a new project using Ollama and saves it to the database.
    """
    try:
        # Step 1: Generate the project using the Ollama service
        ollama_response_json = await ollama_service.generate_project(request.prompt, request.category)

        if not ollama_response_json:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to generate project from Ollama service."
            )

        # Step 2: Create a new project document from the JSON response
        new_project_data = {
            'title': ollama_response_json.get('name', 'Generated Project'),
            'focus_domain': ollama_response_json.get('category'),
            'description': ollama_response_json.get('description'),
            'projects': ollama_response_json.get('projects', []),
            'ai_subcategories': {},
            'ai_specialization': {},
            'generated_at': datetime.utcnow().isoformat(),
            'total_projects': len(ollama_response_json.get('projects', [])),
            'version': '1.0.0'
        }
        
        new_project = Project(**new_project_data)

        # Step 3: Save the new project to MongoDB
        db = get_db()
        result = db.projects.insert_one(new_project.to_dict())
        
        # Step 4: Return the saved project with its new ID
        return {"id": str(result.inserted_id), **ollama_response_json}

    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"Error generating and saving project: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while generating the project: {str(e)}"
        )

@router.get("/raw")
async def get_all_projects_raw():
    """Get all projects directly from database or fallback to mock data"""
    try:
        # Try database first
        try:
            db = get_db()
            if db is not None:
                projects = list(db.projects.find())
                
                if projects:
                    # Convert ObjectId to string for JSON serialization
                    for project in projects:
                        if '_id' in project:
                            project['id'] = str(project['_id'])
                            project['_id'] = str(project['_id'])
                        if 'created_at' in project:
                            project['created_at'] = str(project['created_at'])
                        if 'updated_at' in project:
                            project['updated_at'] = str(project['updated_at'])
                            
                    logger.info(f"Found {len(projects)} raw projects from database")
                    return {"projects": projects, "count": len(projects)}
                else:
                    logger.warning("No projects found in database")
        except Exception as db_error:
            logger.warning(f"Database error: {db_error}")
        
        # Fallback to mock data
        if MOCK_AVAILABLE:
            logger.info("Using mock data as fallback")
            projects = mock_get_all()
            logger.info(f"Returning {len(projects)} mock projects")
            return {"projects": projects, "count": len(projects)}
        else:
            logger.error("No mock data available")
            return {"projects": [], "count": 0, "error": "No data source available"}
        
    except Exception as e:
        logger.error(f"Error fetching raw projects: {e}")
        return {"projects": [], "count": 0, "error": str(e)}

@router.get("/title/{title}")
async def get_project_by_title_raw(title: str):
    """Get project by title using direct database query or fallback to mock data"""
    try:
        # Try database first
        try:
            db = get_db()
            if db is not None:
                project = db.projects.find_one({"title": {"$regex": title, "$options": "i"}})
                
                if project:
                    # Convert ObjectId to string for JSON serialization
                    if '_id' in project:
                        project['id'] = str(project['_id'])
                        project['_id'] = str(project['_id'])
                    if 'created_at' in project:
                        project['created_at'] = str(project['created_at'])
                    if 'updated_at' in project:
                        project['updated_at'] = str(project['updated_at'])
                        
                    logger.info(f"Found project by title from database: {project.get('title')}")
                    return project
                else:
                    logger.warning(f"Project with title '{title}' not found in database")
        except Exception as db_error:
            logger.warning(f"Database error: {db_error}")
        
        # Fallback to mock data
        if MOCK_AVAILABLE:
            logger.info("Using mock data as fallback")
            project = mock_get_by_title(title)
            if project:
                logger.info(f"Found project by title from mock data: {project.get('title')}")
                return project
            else:
                logger.warning(f"Project with title '{title}' not found in mock data")
        
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Project with title '{title}' not found"
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error fetching project by title: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch project by title"
        )

@router.get("/")
async def get_all_projects():
    """Get all projects (fallback to raw)"""
    try:
        raw_response = await get_all_projects_raw()
        return raw_response.get("projects", [])
    except Exception as e:
        logger.error(f"Error in fallback endpoint: {e}")
        return []

@router.get("/test")
async def test_projects():
    """Test endpoint to verify API is working"""
    try:
        logger.info("Testing projects API")
        
        # Test database connection
        db_status = "disconnected"
        try:
            db = get_db()
            if db is not None:
                # Try to ping the database
                db.command('ping')
                db_status = "connected"
        except Exception as db_error:
            logger.warning(f"Database test failed: {db_error}")
        
        # Test mock data
        mock_status = "available" if MOCK_AVAILABLE else "unavailable"
        mock_count = len(mock_get_all()) if MOCK_AVAILABLE else 0
        
        return {
            "status": "ok",
            "database": db_status,
            "mock_data": mock_status,
            "mock_projects_count": mock_count,
            "timestamp": "2024-01-01T00:00:00Z"
        }
    
        
    except Exception as e:
        logger.error(f"Error in test_projects: {e}")
        raise HTTPException(status_code=500, detail=f"Test failed: {str(e)}")
# In project.py, add this new endpoint

@router.get("/all_domains")
async def get_all_domains():
    """Get all domain documents from the database."""
    try:
        db = get_db()
        if db is not None:
            all_domains = list(db.projects.find())
            for domain_doc in all_domains:
                domain_doc['_id'] = str(domain_doc['_id'])
            return {"domains": all_domains, "count": len(all_domains)}
        else:
            raise HTTPException(status_code=500, detail="Database connection failed")
    except Exception as e:
        logger.error(f"Error fetching all domains: {e}")
        raise HTTPException(status_code=500, detail=str(e))