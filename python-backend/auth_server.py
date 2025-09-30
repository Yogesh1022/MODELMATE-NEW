#!/usr/bin/env python3
"""
Working MongoDB-based authentication server
"""

import os
import sys
from pathlib import Path

# Add current directory to path
current_dir = Path(__file__).parent
sys.path.insert(0, str(current_dir))

from fastapi import FastAPI, HTTPException, status, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from datetime import datetime, timedelta
import jwt
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import database and models
from config.database import init_db, get_db
from models.user import User

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="SDLC Dashboard Auth Server")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://localhost:5174"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Pydantic models
class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    confirm_password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: str
    email: str
    username: str
    role: str
    created_at: datetime
    is_active: bool

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

def create_access_token(user_data: dict) -> str:
    """Create a JWT token"""
    payload = {
        "sub": user_data["id"],
        "email": user_data["email"],
        "exp": datetime.utcnow() + timedelta(hours=24)
    }
    return jwt.encode(payload, os.getenv('JWT_SECRET_KEY', 'test_secret'), algorithm="HS256")

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    try:
        mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/sdlc_dashboard')
        init_db(mongo_uri)
        logger.info("Database connected successfully")
        
        # Create test users
        test_users = [
            {"email": "test@example.com", "password": "password123", "username": "testuser"},
            {"email": "yogeshvarchaudhari8@gmail.com", "password": "password123", "username": "yogesh"}
        ]
        
        for user_data in test_users:
            existing_user = User.find_by_email(user_data["email"])
            if not existing_user:
                test_user = User(
                    email=user_data["email"],
                    password=User.hash_password(user_data["password"]),
                    role="user"
                )
                test_user.username = user_data["username"]
                test_user.save()
                logger.info(f"Created test user: {user_data['email']}")
        
    except Exception as e:
        logger.error(f"Startup error: {e}")

@app.get("/")
async def root():
    return {"message": "SDLC Dashboard Auth Server", "status": "running"}

@app.post("/api/auth/register", response_model=TokenResponse)
async def register(user_data: UserRegister):
    """Register a new user"""
    try:
        if user_data.password != user_data.confirm_password:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Passwords do not match"
            )
        
        existing_user = User.find_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered"
            )
        
        new_user = User(
            email=user_data.email,
            password=User.hash_password(user_data.password),
            role="user"
        )
        new_user.username = user_data.username
        new_user.save()
        
        user_response_data = {
            "id": str(new_user._id),
            "email": new_user.email,
            "username": new_user.username,
            "role": new_user.role,
            "created_at": new_user.created_at,
            "is_active": new_user.is_active
        }
        
        access_token = create_access_token(user_response_data)
        user_response = UserResponse(**user_response_data)
        
        return TokenResponse(
            access_token=access_token,
            token_type="bearer",
            user=user_response
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Registration error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Registration failed: {str(e)}"
        )

@app.post("/api/auth/login", response_model=TokenResponse)
async def login(user_data: UserLogin):
    """Login user"""
    try:
        user = User.find_by_email(user_data.email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Account is disabled"
            )
        
        if not User.verify_password(user_data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        # Update last login
        user.update_last_login()
        
        user_response_data = {
            "id": str(user._id),
            "email": user.email,
            "username": user.username,
            "role": user.role,
            "created_at": user.created_at,
            "is_active": user.is_active
        }
        
        access_token = create_access_token(user_response_data)
        user_response = UserResponse(**user_response_data)
        
        return TokenResponse(
            access_token=access_token,
            token_type="bearer",
            user=user_response
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Login failed: {str(e)}"
        )

@app.post("/api/auth/verify")
async def verify_token(authorization: str = Header(None)):
    """Verify JWT token"""
    try:
        if not authorization or not authorization.startswith("Bearer "):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authorization header"
            )
        
        token = authorization.split(" ")[1]
        
        payload = jwt.decode(token, os.getenv('JWT_SECRET_KEY', 'test_secret'), algorithms=["HS256"])
        user_id = payload.get("sub")
        
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token"
            )
        
        user = User.find_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found"
            )
        
        user_response_data = {
            "id": str(user._id),
            "email": user.email,
            "username": user.username,
            "role": user.role,
            "created_at": user.created_at,
            "is_active": user.is_active
        }
        
        return {"user": user_response_data, "valid": True}
        
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired"
        )
    except jwt.JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    except Exception as e:
        logger.error(f"Token verification error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Token verification failed"
        )

if __name__ == "__main__":
    import uvicorn
    print("Starting SDLC Dashboard Authentication Server...")
    print("=" * 60)
    print("Available test accounts:")
    print("1. Email: test@example.com | Password: password123")
    print("2. Email: yogeshvarchaudhari8@gmail.com | Password: password123")
    print("=" * 60)
    uvicorn.run(app, host="0.0.0.0", port=8001)