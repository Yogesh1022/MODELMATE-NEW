from datetime import datetime
from typing import Optional, Dict, Any
import bcrypt
from bson import ObjectId
from config.database import get_db
import re

class User:
    def __init__(self, email: str, password: str = None, role: str = "user", _id: ObjectId = None):
        self._id = _id or ObjectId()
        self.email = email.lower().strip()
        self.password = password
        self.role = role
        self.username = email.split('@')[0]  # Default username from email
        self.created_at = datetime.utcnow()
        self.last_login = None
        self.is_active = True
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_password(password: str) -> bool:
        """Validate password strength"""
        if not password:
            return False
        if len(password) < 8:
            return False
        # Check for at least one uppercase, one lowercase, one digit, and one special character
        if not any(c.isupper() for c in password):
            return False
        if not any(c.islower() for c in password):
            return False
        if not any(c.isdigit() for c in password):
            return False
        if not any(c in '!@#$%^&*()_+-=[]{}|;:,.<>?' for c in password):
            return False
        return True
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash password using bcrypt"""
        if not password:
            return None
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        """Verify password against hash"""
        if not password or not hashed:
            return False
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
    def to_dict(self, include_password: bool = False) -> Dict[str, Any]:
        """Convert user to dictionary"""
        user_dict = {
            '_id': str(self._id),
            'email': self.email,
            'username': self.username,
            'role': self.role,
            'created_at': self.created_at,
            'last_login': self.last_login,
            'is_active': self.is_active
        }
        
        if include_password and self.password:
            user_dict['password'] = self.password
            
        return user_dict
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> Optional['User']:
        """Create User instance from dictionary"""
        if not data:
            return None
            
        user = cls(
            email=data['email'],
            role=data.get('role', 'user'),
            _id=ObjectId(data['_id']) if '_id' in data else None
        )
        
        # Set password without hashing (already hashed in DB)
        user.password = data.get('password')
        
        if 'username' in data:
            user.username = data['username']
        if 'created_at' in data:
            user.created_at = data['created_at']
        if 'last_login' in data:
            user.last_login = data['last_login']
        if 'is_active' in data:
            user.is_active = data['is_active']
            
        return user
    
    def save(self) -> bool:
        """Save user to database"""
        try:
            db = get_db()
            
            # Validate data
            if not self.validate_email(self.email):
                raise ValueError("Invalid email format")
            
            if self.password and not self.password.startswith('$2b$'):
                if not self.validate_password(self.password):
                    raise ValueError("Password must be at least 8 characters long and contain uppercase, lowercase, digit, and special character")
                self.password = self.hash_password(self.password)
            
            # Check if email exists
            existing_email = db.users.find_one({'email': self.email})
            if existing_email and str(existing_email['_id']) != str(self._id):
                raise ValueError("Email already registered")
            
            # Check if username exists
            existing_username = db.users.find_one({'username': self.username})
            if existing_username and str(existing_username['_id']) != str(self._id):
                raise ValueError("Username already taken")
            
            user_data = self.to_dict(include_password=True)
            user_data['_id'] = self._id
            
            # Insert or update
            result = db.users.replace_one(
                {'_id': self._id},
                user_data,
                upsert=True
            )
            
            return result.acknowledged
            
        except Exception as e:
            raise Exception(f"Failed to save user: {str(e)}")
    
    @classmethod
    def find_by_email(cls, email: str) -> Optional['User']:
        """Find user by email"""
        try:
            db = get_db()
            user_data = db.users.find_one({'email': email.lower().strip()})
            return cls.from_dict(user_data)
            
        except Exception as e:
            raise Exception(f"Failed to find user: {str(e)}")
    
    @classmethod
    def find_by_username(cls, username: str) -> Optional['User']:
        """Find user by username"""
        try:
            db = get_db()
            user_data = db.users.find_one({'username': username})
            return cls.from_dict(user_data)
            
        except Exception as e:
            raise Exception(f"Failed to find user by username: {str(e)}")
    
    @classmethod
    def find_by_id(cls, user_id: str) -> Optional['User']:
        """Find user by ID"""
        try:
            db = get_db()
            user_data = db.users.find_one({'_id': ObjectId(user_id)})
            return cls.from_dict(user_data)
            
        except Exception as e:
            raise Exception(f"Failed to find user: {str(e)}")
    
    def update_last_login(self) -> bool:
        """Update last login timestamp"""
        try:
            db = get_db()
            self.last_login = datetime.utcnow()
            
            result = db.users.update_one(
                {'_id': self._id},
                {'$set': {'last_login': self.last_login}}
            )
            
            return result.acknowledged
            
        except Exception as e:
            raise Exception(f"Failed to update last login: {str(e)}")
    
    @classmethod
    def get_all_users(cls, skip: int = 0, limit: int = 10) -> list:
        """Get all users with pagination"""
        try:
            db = get_db()
            users_data = db.users.find().skip(skip).limit(limit)
            return [cls.from_dict(user_data) for user_data in users_data]
            
        except Exception as e:
            raise Exception(f"Failed to get users: {str(e)}")
    
    def delete(self) -> bool:
        """Delete user from database"""
        try:
            db = get_db()
            result = db.users.delete_one({'_id': self._id})
            return result.deleted_count > 0
            
        except Exception as e:
            raise Exception(f"Failed to delete user: {str(e)}")
