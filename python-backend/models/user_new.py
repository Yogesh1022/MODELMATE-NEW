from datetime import datetime
from typing import Optional, Dict, Any
import bcrypt
from bson import ObjectId
from config.database import get_db
import re

class User:
    def __init__(self, username: str, email: str, password: str = None, role: str = "user", _id: ObjectId = None):
        self._id = _id or ObjectId()
        self.username = username
        self.email = email.lower().strip()
        self.password = self.hash_password(password) if password else None
        self.role = role
        self.created_at = datetime.utcnow()
        self.last_login = None
        self.is_active = True
        
    @property
    def id(self):
        return self._id

    def to_dict(self, include_password: bool = False) -> Dict[str, Any]:
        """Convert user to dictionary"""
        user_dict = {
            '_id': self._id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at,
            'last_login': self.last_login,
            'is_active': self.is_active
        }
        if include_password:
            user_dict['password'] = self.password
        return user_dict

    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_password(password: str) -> bool:
        """Validate password strength"""
        return len(password) >= 6
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash password using bcrypt"""
        if not password:
            return None
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    def verify_password(self, password: str) -> bool:
        """Verify password against hash"""
        if not self.password or not password:
            return False
        return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))
    
    @classmethod
    async def create(cls, username: str, email: str, password: str) -> 'User':
        """Create a new user"""
        db = await get_db()
        user = cls(username=username, email=email, password=password)
        result = await db.users.insert_one(user.to_dict(include_password=True))
        user._id = result.inserted_id
        return user
    
    @classmethod
    async def find_by_email(cls, email: str) -> Optional['User']:
        """Find user by email"""
        db = await get_db()
        user_data = await db.users.find_one({"email": email.lower().strip()})
        if user_data:
            user = cls(
                username=user_data.get("username"),
                email=user_data["email"],
                role=user_data.get("role", "user"),
                _id=user_data["_id"]
            )
            user.password = user_data.get("password")
            user.last_login = user_data.get("last_login")
            user.created_at = user_data.get("created_at", user.created_at)
            user.is_active = user_data.get("is_active", True)
            return user
        return None
    
    async def update_last_login(self):
        """Update last login timestamp"""
        db = await get_db()
        self.last_login = datetime.utcnow()
        await db.users.update_one(
            {"_id": self._id},
            {"$set": {"last_login": self.last_login}}
        )
