from datetime import datetime
from typing import Optional, Dict, Any, List
from bson import ObjectId
from config.database import get_db
import re

class Project:
    CATEGORIES = ['AI', 'ML', 'Cyber', 'Web', 'App', 'Software Engineering', 'Blockchain', 'IoT', 'Data Science']
    DIFFICULTIES = ['Beginner', 'Intermediate', 'Advanced']
    
    def __init__(self, title: str, description: str, version: str = "1.0.0", 
                 focus_domain: str = "", subcategories: List[str] = None, 
                 ai_subcategories: Dict = None, projects: List[Dict] = None, 
                 generated_at: str = None, total_projects: int = 0, 
                 ai_specialization: Dict = None, _id: ObjectId = None):
        self._id = _id or ObjectId()
        self.title = title.strip()
        self.description = description.strip()
        self.version = version
        self.focus_domain = focus_domain
        self.subcategories = subcategories or []
        self.ai_subcategories = ai_subcategories or {}
        self.projects = projects or []
        self.generated_at = generated_at or datetime.utcnow().isoformat()
        self.total_projects = total_projects
        self.ai_specialization = ai_specialization or {}
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    @staticmethod
    def find_by_title(title: str):
        """Find project by title"""
        try:
            db = get_db()
            project_data = db.projects.find_one({"title": {"$regex": title, "$options": "i"}})
            
            if project_data:
                return Project(
                    title=project_data.get("title", ""),
                    description=project_data.get("description", ""),
                    version=project_data.get("version", "1.0.0"),
                    focus_domain=project_data.get("focus_domain", ""),
                    subcategories=project_data.get("subcategories", []),
                    ai_subcategories=project_data.get("ai_subcategories", {}),
                    projects=project_data.get("projects", []),
                    generated_at=project_data.get("generated_at", ""),
                    total_projects=project_data.get("total_projects", 0),
                    ai_specialization=project_data.get("ai_specialization", {}),
                    _id=project_data.get("_id")
                )
            return None
        except Exception as e:
            print(f"Error finding project by title: {e}")
            return None
    
    @staticmethod
    def find_all():
        """Find all projects"""
        try:
            db = get_db()
            projects = []
            
            for project_data in db.projects.find():
                project = Project(
                    title=project_data.get("title", ""),
                    description=project_data.get("description", ""),
                    version=project_data.get("version", "1.0.0"),
                    focus_domain=project_data.get("focus_domain", ""),
                    subcategories=project_data.get("subcategories", []),
                    ai_subcategories=project_data.get("ai_subcategories", {}),
                    projects=project_data.get("projects", []),
                    generated_at=project_data.get("generated_at", ""),
                    total_projects=project_data.get("total_projects", 0),
                    ai_specialization=project_data.get("ai_specialization", {}),
                    _id=project_data.get("_id")
                )
                projects.append(project)
            
            return projects
        except Exception as e:
            print(f"Error finding all projects: {e}")
            return []
    
    @staticmethod
    def find_by_category(category: str):
        """Find projects by category/focus_domain"""
        try:
            db = get_db()
            projects = []
            
            # Search in focus_domain and subcategories
            query = {
                "$or": [
                    {"focus_domain": {"$regex": category, "$options": "i"}},
                    {"subcategories": {"$regex": category, "$options": "i"}}
                ]
            }
            
            for project_data in db.projects.find(query):
                project = Project(
                    title=project_data.get("title", ""),
                    description=project_data.get("description", ""),
                    version=project_data.get("version", "1.0.0"),
                    focus_domain=project_data.get("focus_domain", ""),
                    subcategories=project_data.get("subcategories", []),
                    ai_subcategories=project_data.get("ai_subcategories", {}),
                    projects=project_data.get("projects", []),
                    generated_at=project_data.get("generated_at", ""),
                    total_projects=project_data.get("total_projects", 0),
                    ai_specialization=project_data.get("ai_specialization", {}),
                    _id=project_data.get("_id")
                )
                projects.append(project)
            
            return projects
        except Exception as e:
            print(f"Error finding projects by category: {e}")
            return []
    
    @staticmethod
    def search_projects(query: str):
        """Search projects by text"""
        try:
            db = get_db()
            projects = []
            
            # Text search in title and description
            search_query = {
                "$or": [
                    {"title": {"$regex": query, "$options": "i"}},
                    {"description": {"$regex": query, "$options": "i"}},
                    {"focus_domain": {"$regex": query, "$options": "i"}}
                ]
            }
            
            for project_data in db.projects.find(search_query):
                project = Project(
                    title=project_data.get("title", ""),
                    description=project_data.get("description", ""),
                    version=project_data.get("version", "1.0.0"),
                    focus_domain=project_data.get("focus_domain", ""),
                    subcategories=project_data.get("subcategories", []),
                    ai_subcategories=project_data.get("ai_subcategories", {}),
                    projects=project_data.get("projects", []),
                    generated_at=project_data.get("generated_at", ""),
                    total_projects=project_data.get("total_projects", 0),
                    ai_specialization=project_data.get("ai_specialization", {}),
                    _id=project_data.get("_id")
                )
                projects.append(project)
            
            return projects
        except Exception as e:
            print(f"Error searching projects: {e}")
            return []
    
    def save(self):
        """Save project to database"""
        try:
            db = get_db()
            self.updated_at = datetime.utcnow()
            
            project_dict = {
                "title": self.title,
                "description": self.description,
                "version": self.version,
                "focus_domain": self.focus_domain,
                "subcategories": self.subcategories,
                "ai_subcategories": self.ai_subcategories,
                "projects": self.projects,
                "generated_at": self.generated_at,
                "total_projects": self.total_projects,
                "ai_specialization": self.ai_specialization,
                "created_at": self.created_at,
                "updated_at": self.updated_at
            }
            
            if self._id:
                db.projects.update_one({"_id": self._id}, {"$set": project_dict})
            else:
                result = db.projects.insert_one(project_dict)
                self._id = result.inserted_id
            
            return True
        except Exception as e:
            print(f"Error saving project: {e}")
            return False
    
    def to_dict(self):
        """Convert project to dictionary"""
        return {
            "id": str(self._id),
            "title": self.title,
            "description": self.description,
            "version": self.version,
            "focus_domain": self.focus_domain,
            "subcategories": self.subcategories,
            "ai_subcategories": self.ai_subcategories,
            "projects": self.projects,
            "generated_at": self.generated_at,
            "total_projects": self.total_projects,
            "ai_specialization": self.ai_specialization,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }
        
#         # Remove special characters and split into words
#         words = re.findall(r'\b\w{4,}\b', content)
        
#         # Common words to exclude
#         common_words = {
#             'this', 'that', 'with', 'have', 'will', 'from', 'they', 'been', 'were', 
#             'said', 'each', 'which', 'their', 'time', 'would', 'there', 'could',
#             'project', 'system', 'application', 'software', 'development', 'using'
#         }
        
#         # Filter and get unique words
#         unique_words = list(set(word for word in words if word not in common_words))
        
#         # Return top 10 most relevant tags
#         self.tags = unique_words[:10]
#         return self.tags
    
#     def to_dict(self) -> Dict[str, Any]:
#         """Convert project to dictionary"""
#         return {
#             '_id': str(self._id),
#             'name': self.name,
#             'category': self.category,
#             'description': self.description,
#             'idea': self.idea,
#             'sdlc': self.sdlc,
#             'diagrams': self.diagrams,
#             'tags': self.tags,
#             'difficulty': self.difficulty,
#             'estimated_duration': self.estimated_duration,
#             'created_by': self.created_by,
#             'is_generated': self.is_generated,
#             'created_at': self.created_at,
#             'updated_at': self.updated_at
#         }
    
#     @classmethod
#     def from_dict(cls, data: Dict[str, Any]) -> 'Project':
#         """Create Project instance from dictionary"""
#         project = cls(
#             name=data['name'],
#             category=data['category'],
#             description=data['description'],
#             idea=data['idea'],
#             sdlc=data['sdlc'],
#             diagrams=data['diagrams'],
#             _id=ObjectId(data['_id']) if '_id' in data else None
#         )
        
#         # Set optional fields
#         project.tags = data.get('tags', [])
#         project.difficulty = data.get('difficulty', 'Intermediate')
#         project.estimated_duration = data.get('estimated_duration', '2-4 weeks')
#         project.created_by = data.get('created_by')
#         project.is_generated = data.get('is_generated', False)
        
#         if 'created_at' in data:
#             project.created_at = data['created_at']
#         if 'updated_at' in data:
#             project.updated_at = data['updated_at']
            
#         return project
    
#     def save(self) -> bool:
#         """Save project to database"""
#         try:
#             db = get_db()
            
#             # Validate data
#             if not self.name or len(self.name.strip()) == 0:
#                 raise ValueError("Project name is required")
            
#             if not self.validate_category(self.category):
#                 raise ValueError(f"Invalid category. Must be one of: {', '.join(self.CATEGORIES)}")
            
#             if not self.description or len(self.description.strip()) < 50:
#                 raise ValueError("Description must be at least 50 characters long")
            
#             if not self.idea or len(self.idea.strip()) < 20:
#                 raise ValueError("Idea must be at least 20 characters long")
            
#             if not self.validate_sdlc(self.sdlc):
#                 raise ValueError("Invalid SDLC structure")
            
#             if not self.validate_diagrams(self.diagrams):
#                 raise ValueError("Invalid diagrams structure")
            
#             # Generate tags if empty
#             if not self.tags:
#                 self.generate_tags()
            
#             # Update timestamp
#             self.updated_at = datetime.utcnow()
            
#             project_data = self.to_dict()
#             project_data['_id'] = self._id
            
#             # Insert or update
#             result = db.projects.replace_one(
#                 {'_id': self._id},
#                 project_data,
#                 upsert=True
#             )
            
#             return result.acknowledged
            
#         except Exception as e:
#             raise Exception(f"Failed to save project: {str(e)}")
    
#     @classmethod
#     def find_by_id(cls, project_id: str) -> Optional['Project']:
#         """Find project by ID"""
#         try:
#             db = get_db()
#             project_data = db.projects.find_one({'_id': ObjectId(project_id)})
            
#             if project_data:
#                 return cls.from_dict(project_data)
#             return None
            
#         except Exception as e:
#             raise Exception(f"Failed to find project: {str(e)}")
    
#     @classmethod
#     def find_by_category(cls, category: str, skip: int = 0, limit: int = 10) -> List['Project']:
#         """Find projects by category"""
#         try:
#             db = get_db()
#             projects_data = db.projects.find({'category': category}).skip(skip).limit(limit).sort('created_at', -1)
            
#             return [cls.from_dict(project_data) for project_data in projects_data]
            
#         except Exception as e:
#             raise Exception(f"Failed to find projects by category: {str(e)}")
    
#     @classmethod
#     def search_projects(cls, query: str, category: str = None, skip: int = 0, limit: int = 10) -> List['Project']:
#         """Search projects by text query"""
#         try:
#             db = get_db()
            
#             # Build search filter
#             search_filter = {'$text': {'$search': query}}
            
#             if category:
#                 search_filter['category'] = category
            
#             projects_data = db.projects.find(search_filter).skip(skip).limit(limit).sort('created_at', -1)
            
#             return [cls.from_dict(project_data) for project_data in projects_data]
            
#         except Exception as e:
#             raise Exception(f"Failed to search projects: {str(e)}")
    
#     @classmethod
#     def get_all_projects(cls, skip: int = 0, limit: int = 10) -> List['Project']:
#         """Get all projects with pagination"""
#         try:
#             db = get_db()
#             projects_data = db.projects.find().skip(skip).limit(limit).sort('created_at', -1)
            
#             return [cls.from_dict(project_data) for project_data in projects_data]
            
#         except Exception as e:
#             raise Exception(f"Failed to get projects: {str(e)}")
    
#     @classmethod
#     def get_categories(cls) -> List[str]:
#         """Get all available categories"""
#         return cls.CATEGORIES.copy()
    
#     def delete(self) -> bool:
#         """Delete project from database"""
#         try:
#             db = get_db()
#             result = db.projects.delete_one({'_id': self._id})
            
#             return result.deleted_count > 0
            
#         except Exception as e:
#             raise Exception(f"Failed to delete project: {str(e)}")
    
#     @classmethod
#     def count_by_category(cls, category: str = None) -> int:
#         """Count projects by category"""
#         try:
#             db = get_db()
            
#             if category:
#                 return db.projects.count_documents({'category': category})
#             else:
#                 return db.projects.count_documents({})
                
#         except Exception as e:
#             raise Exception(f"Failed to count projects: {str(e)}")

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
            project_data = db.projects.find_one({'_id': ObjectId(project_id)})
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
