from fastapi import APIRouter, HTTPException, status
from config.database import get_db
import logging

logger = logging.getLogger(__name__)

# Create router
router = APIRouter()

@router.get("/raw")
async def get_all_projects_raw():
    """Get all projects directly from database"""
    try:
        db = get_db()
        projects = list(db.projects.find())
        
        # Convert ObjectId to string for JSON serialization
        for project in projects:
            if '_id' in project:
                project['id'] = str(project['_id'])
                project['_id'] = str(project['_id'])
            if 'created_at' in project:
                project['created_at'] = str(project['created_at'])
            if 'updated_at' in project:
                project['updated_at'] = str(project['updated_at'])
                
        logger.info(f"Found {len(projects)} raw projects")
        return {"projects": projects, "count": len(projects)}
        
    except Exception as e:
        logger.error(f"Error fetching raw projects: {e}")
        return {"projects": [], "count": 0, "error": str(e)}

@router.get("/title/{title}")
async def get_project_by_title_raw(title: str):
    """Get project by title using direct database query"""
    try:
        db = get_db()
        project = db.projects.find_one({"title": {"$regex": title, "$options": "i"}})
        
        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Project with title '{title}' not found"
            )
            
        # Convert ObjectId to string for JSON serialization
        if '_id' in project:
            project['id'] = str(project['_id'])
            project['_id'] = str(project['_id'])
        if 'created_at' in project:
            project['created_at'] = str(project['created_at'])
        if 'updated_at' in project:
            project['updated_at'] = str(project['updated_at'])
            
        logger.info(f"Found project by title: {project.get('title')}")
        return project
        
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
