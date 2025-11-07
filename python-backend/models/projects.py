from datetime import datetime
from typing import Optional, Dict, Any, List
from bson import ObjectId
from config.database import get_db
import re


class Project:
    CATEGORIES = [
        'AI', 'ML', 'Cyber', 'Web', 'App',
        'Software Engineering', 'Blockchain', 'IoT', 'Data Science'
    ]
    DIFFICULTIES = ['Beginner', 'Intermediate', 'Advanced']

    def __init__(
        self,
        name: str,
        category: str,
        description: str,
        idea: str,
        sdlc: Dict[str, str],
        diagrams: Dict[str, str],
        _id: ObjectId = None
    ):
        self._id = _id or ObjectId()
        self.name = name.strip()
        self.category = category
        self.description = description.strip()
        self.idea = idea.strip()
        self.sdlc = sdlc
        self.diagrams = diagrams
        self.tags: List[str] = []
        self.difficulty = 'Intermediate'
        self.estimated_duration = '2-4 weeks'
        self.created_by: Optional[str] = None
        self.is_generated = False
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    # ---------- Validation ----------
    @staticmethod
    def validate_category(category: str) -> bool:
        return category in Project.CATEGORIES

    @staticmethod
    def validate_sdlc(sdlc: Dict[str, str]) -> bool:
        required_phases = [
            'requirements', 'design', 'implementation',
            'testing', 'deployment', 'maintenance'
        ]
        return all(
            phase in sdlc and isinstance(sdlc[phase], str) and len(sdlc[phase].strip()) > 0
            for phase in required_phases
        )

    @staticmethod
    def validate_diagrams(diagrams: Dict[str, str]) -> bool:
        required_diagrams = ['class', 'sequence', 'flowchart', 'use_case', 'erd']
        return all(
            diagram in diagrams and isinstance(diagrams[diagram], str) and len(diagrams[diagram].strip()) > 0
            for diagram in required_diagrams
        )

    # ---------- Tags ----------
    def generate_tags(self) -> List[str]:
        """Generate tags from project content"""
        content = f"{self.name} {self.description} {self.idea}".lower()
        words = re.findall(r'\b\w{4,}\b', content)

        common_words = {
            'this', 'that', 'with', 'have', 'will', 'from', 'they', 'been',
            'were', 'said', 'each', 'which', 'their', 'time', 'would',
            'there', 'could', 'project', 'system', 'application',
            'software', 'development', 'using'
        }

        unique_words = list(set(word for word in words if word not in common_words))
        self.tags = unique_words[:10]
        return self.tags

    # ---------- Serialization ----------
    def to_dict(self) -> Dict[str, Any]:
        return {
            '_id': str(self._id),
            'name': self.name,
            'category': self.category,
            'description': self.description,
            'idea': self.idea,
            'sdlc': self.sdlc,
            'diagrams': self.diagrams,
            'tags': self.tags,
            'difficulty': self.difficulty,
            'estimated_duration': self.estimated_duration,
            'created_by': self.created_by,
            'is_generated': self.is_generated,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Project':
        project = cls(
            name=data['name'],
            category=data['category'],
            description=data['description'],
            idea=data['idea'],
            sdlc=data['sdlc'],
            diagrams=data['diagrams'],
            _id=ObjectId(data['_id']) if '_id' in data else None
        )
        project.tags = data.get('tags', [])
        project.difficulty = data.get('difficulty', 'Intermediate')
        project.estimated_duration = data.get('estimated_duration', '2-4 weeks')
        project.created_by = data.get('created_by')
        project.is_generated = data.get('is_generated', False)

        if 'created_at' in data:
            project.created_at = data['created_at']
        if 'updated_at' in data:
            project.updated_at = data['updated_at']

        return project

    # ---------- Database Operations ----------
    def save(self) -> bool:
        try:
            db = get_db()

            if not self.name:
                raise ValueError("Project name is required")

            if not self.validate_category(self.category):
                raise ValueError(f"Invalid category. Must be one of: {', '.join(self.CATEGORIES)}")

            if not self.description or len(self.description.strip()) < 50:
                raise ValueError("Description must be at least 50 characters long")

            if not self.idea or len(self.idea.strip()) < 20:
                raise ValueError("Idea must be at least 20 characters long")

            if not self.validate_sdlc(self.sdlc):
                raise ValueError("Invalid SDLC structure")

            if not self.validate_diagrams(self.diagrams):
                raise ValueError("Invalid diagrams structure")

            if not self.tags:
                self.generate_tags()

            self.updated_at = datetime.utcnow()

            project_data = self.to_dict()
            project_data['_id'] = self._id

            result = db.projects.replace_one({'_id': self._id}, project_data, upsert=True)
            return result.acknowledged

        except Exception as e:
            raise Exception(f"Failed to save project: {str(e)}")

    @classmethod
    def find_by_id(cls, project_id: str) -> Optional['Project']:
        try:
            db = get_db()
            # Try to find by string 'id' first
            project_data = db.projects.find_one({'id': project_id})
            if not project_data:
                # Try by ObjectId '_id'
                try:
                    project_data = db.projects.find_one({'_id': ObjectId(project_id)})
                except Exception:
                    project_data = None
            return cls.from_dict(project_data) if project_data else None
        except Exception as e:
            raise Exception(f"Failed to find project: {str(e)}")

    @classmethod
    def find_by_category(cls, category: str, skip: int = 0, limit: int = 10) -> List['Project']:
        try:
            db = get_db()
            projects_data = db.projects.find({'category': category}).skip(skip).limit(limit).sort('created_at', -1)
            return [cls.from_dict(project_data) for project_data in projects_data]
        except Exception as e:
            raise Exception(f"Failed to find projects by category: {str(e)}")

    @classmethod
    def search_projects(cls, query: str, category: str = None, skip: int = 0, limit: int = 10) -> List['Project']:
        try:
            db = get_db()
            search_filter = {'$text': {'$search': query}}
            if category:
                search_filter['category'] = category

            projects_data = db.projects.find(search_filter).skip(skip).limit(limit).sort('created_at', -1)
            return [cls.from_dict(project_data) for project_data in projects_data]
        except Exception as e:
            raise Exception(f"Failed to search projects: {str(e)}")

    @classmethod
    def search_by_title(cls, title_query: str, category: str = None, skip: int = 0, limit: int = 10) -> List['Project']:
        """Search projects by title (name field) with optional category filter"""
        try:
            db = get_db()
            
            # Create a regex pattern for case-insensitive title search
            title_pattern = {'$regex': title_query, '$options': 'i'}
            search_filter = {'name': title_pattern}
            
            if category:
                search_filter['category'] = category
            
            projects_data = db.projects.find(search_filter).skip(skip).limit(limit).sort('created_at', -1)
            return [cls.from_dict(project_data) for project_data in projects_data]
            
        except Exception as e:
            raise Exception(f"Failed to search projects by title: {str(e)}")

    @classmethod
    def find_projects_by_domain(cls, category: str, title_filter: str = None, skip: int = 0, limit: int = 10) -> List['Project']:
        """Find projects by domain (category) with optional title filtering"""
        try:
            db = get_db()
            
            # Build filter for domain-wise search
            search_filter = {'category': category}
            
            # Add title filter if provided
            if title_filter:
                search_filter['name'] = {'$regex': title_filter, '$options': 'i'}
            
            projects_data = db.projects.find(search_filter).skip(skip).limit(limit).sort('created_at', -1)
            return [cls.from_dict(project_data) for project_data in projects_data]
            
        except Exception as e:
            raise Exception(f"Failed to find projects by domain: {str(e)}")

    @classmethod
    def get_all_projects(cls, skip: int = 0, limit: int = 10) -> List['Project']:
        try:
            db = get_db()
            projects_data = db.projects.find().skip(skip).limit(limit).sort('created_at', -1)
            return [cls.from_dict(project_data) for project_data in projects_data]
        except Exception as e:
            raise Exception(f"Failed to get projects: {str(e)}")

    @classmethod
    def get_categories(cls) -> List[str]:
        return cls.CATEGORIES.copy()

    def delete(self) -> bool:
        try:
            db = get_db()
            result = db.projects.delete_one({'_id': self._id})
            return result.deleted_count > 0
        except Exception as e:
            raise Exception(f"Failed to delete project: {str(e)}")

    @classmethod
    def count_by_category(cls, category: str = None) -> int:
        try:
            db = get_db()
            if category:
                return db.projects.count_documents({'category': category})
            return db.projects.count_documents({})
        except Exception as e:
            raise Exception(f"Failed to count projects: {str(e)}")
    
    @staticmethod
    def find_project_in_file(file_id: str, project_id: str):
        db = get_db()
        try:
            doc = db.projects.find_one({"_id": ObjectId(file_id), "projects.project_id": project_id}, {"projects.$": 1})
            if doc and "projects" in doc and doc["projects"]:
                return doc["projects"][0]  # Return the matched project dict
            return None
        except Exception as e:
            print(f"Error finding project in file: {e}")
            return None
