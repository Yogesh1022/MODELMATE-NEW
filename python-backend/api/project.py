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

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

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
    Generates a new project using Ollama and saves it to the database in the correct domain.
    """
    try:
        logger.info(f"Generating project for category: {request.category}, prompt: {request.prompt}")
        
        # Step 1: Generate the project using the Ollama service
        ollama_response_json = await ollama_service.generate_project(request.prompt, request.category)

        if not ollama_response_json:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to generate project from Ollama service."
            )

        logger.info(f"Generated project data: {ollama_response_json}")

        # Step 2: Map category to domain name
        category_domain_mapping = {
            'Artificial Intelligence': 'Artificial Intelligence',
            'AI': 'Artificial Intelligence', 
            'ai': 'Artificial Intelligence',
            'Machine Learning': 'Artificial Intelligence',
            'ML': 'Artificial Intelligence',
            'Web Development': 'Web Development',
            'Web': 'Web Development',
            'web': 'Web Development',
            'Mobile Development': 'Mobile Development',
            'Mobile': 'Mobile Development',
            'App Development': 'Mobile Development',
            'mobile': 'Mobile Development',
            'Cyber Security': 'Cyber Security',
            'Security': 'Cyber Security',
            'security': 'Cyber Security',
            'Data Science': 'Data Science',
            'Data': 'Data Science',
            'data': 'Data Science',
            'Blockchain': 'Blockchain',
            'blockchain': 'Blockchain',
            'IoT': 'Internet of Things',
            'Internet of Things': 'Internet of Things',
            'iot': 'Internet of Things',
            'Software Engineering': 'Software Engineering',
            'Software': 'Software Engineering',
            'software': 'Software Engineering'
        }
        
        domain_name = category_domain_mapping.get(request.category, request.category)
        logger.info(f"Mapped category '{request.category}' to domain '{domain_name}'")

        # Step 3: Create project data structure
        project_data = {
            "id": f"gen_{int(datetime.utcnow().timestamp())}",
            "name": ollama_response_json.get('name', f'Generated {domain_name} Project'),
            "category": domain_name,
            "description": ollama_response_json.get('description', 'AI generated project'),
            "idea": ollama_response_json.get('idea', request.prompt),
            "difficulty": ollama_response_json.get('difficulty', 'Intermediate'),
            "estimated_duration": ollama_response_json.get('estimated_duration', '2-4 weeks'),
            "tags": ollama_response_json.get('tags', [domain_name, 'AI Generated']),
            "technologies": ollama_response_json.get('technologies', []),
            "sdlc": ollama_response_json.get('sdlc', {}),
            "diagrams": ollama_response_json.get('diagrams', {}),
            "created_by": ollama_response_json.get('created_by', 'AI_GENERATOR'),
            "is_generated": True,
            "created_at": ollama_response_json.get('created_at', datetime.utcnow().isoformat()),
            "updated_at": datetime.utcnow().isoformat(),
            "source_prompt": request.prompt,
            "popularity": 4.0  # Default popularity for new projects
        }

        # Step 4: Find or create the domain document
        db = get_db()
        
        if db is not None:
            # Try to find existing domain document
            domain_doc = db.projects.find_one({
                "$or": [
                    {"title": {"$regex": domain_name, "$options": "i"}},
                    {"focus_domain": {"$regex": domain_name, "$options": "i"}},
                    {"metadata.domain": {"$regex": domain_name, "$options": "i"}}
                ]
            })
            
            if domain_doc:
                logger.info(f"Found existing domain document: {domain_doc.get('title', 'Unknown')}")
                
                # Add the new project to the existing domain
                result = db.projects.update_one(
                    {"_id": domain_doc["_id"]},
                    {
                        "$push": {"projects": project_data},
                        "$inc": {"total_projects": 1},
                        "$set": {"updated_at": datetime.utcnow().isoformat()}
                    }
                )
                
                if result.modified_count > 0:
                    logger.info(f"Successfully added project to existing domain")
                    # Return the project data
                    return {
                        "status": "success",
                        "message": f"Project added to {domain_name} domain",
                        "project": ollama_response_json,
                        "domain_id": str(domain_doc["_id"]),
                        "project_id": project_data["id"]
                    }
                else:
                    raise Exception("Failed to update domain document")
            
            else:
                logger.info(f"Creating new domain document for: {domain_name}")
                
                # Create new domain document
                new_domain_doc = {
                    "title": domain_name,
                    "description": f"Projects related to {domain_name}",
                    "version": "1.0.0",
                    "focus_domain": domain_name,
                    "metadata": {
                        "domain": domain_name,
                        "category": domain_name
                    },
                    "subcategories": [ollama_response_json.get('category', domain_name)],
                    "projects": [project_data],
                    "total_projects": 1,
                    "created_at": datetime.utcnow().isoformat(),
                    "updated_at": datetime.utcnow().isoformat(),
                    "generated_at": datetime.utcnow().isoformat()
                }
                
                result = db.projects.insert_one(new_domain_doc)
                
                if result.inserted_id:
                    logger.info(f"Successfully created new domain document")
                    return {
                        "status": "success", 
                        "message": f"Created new {domain_name} domain with project",
                        "project": ollama_response_json,
                        "domain_id": str(result.inserted_id),
                        "project_id": project_data["id"]
                    }
                else:
                    raise Exception("Failed to create domain document")
        else:
            logger.warning("Database connection not available, returning generated project only")
            return {
                "status": "success",
                "message": "Project generated (database not available)",
                "project": ollama_response_json,
                "project_id": project_data["id"]
            }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating and saving project: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while generating the project: {str(e)}"
        )

@router.get("/categories/mappings")
async def get_category_mappings():
    """Get available category to domain mappings"""
    mappings = {
        'Artificial Intelligence': 'Artificial Intelligence',
        'AI': 'Artificial Intelligence', 
        'ai': 'Artificial Intelligence',
        'Machine Learning': 'Artificial Intelligence',
        'ML': 'Artificial Intelligence',
        'Web Development': 'Web Development',
        'Web': 'Web Development',
        'web': 'Web Development',
        'Mobile Development': 'Mobile Development',
        'Mobile': 'Mobile Development',
        'App Development': 'Mobile Development',
        'mobile': 'Mobile Development',
        'Cyber Security': 'Cyber Security',
        'Security': 'Cyber Security',
        'security': 'Cyber Security',
        'Data Science': 'Data Science',
        'Data': 'Data Science',
        'data': 'Data Science',
        'Blockchain': 'Blockchain',
        'blockchain': 'Blockchain',
        'IoT': 'Internet of Things',
        'Internet of Things': 'Internet of Things',
        'iot': 'Internet of Things',
        'Software Engineering': 'Software Engineering',
        'Software': 'Software Engineering',
        'software': 'Software Engineering'
    }
    
    return {
        "mappings": mappings,
        "supported_domains": list(set(mappings.values())),
        "total_mappings": len(mappings)
    }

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