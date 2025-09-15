from fastapi import APIRouter, HTTPException, Depends, status, Response, Request
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from pydantic import BaseModel, EmailStr, validator
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
import logging
import secrets
from jose import JWTError, jwt
from models.user import User
from utils.auth import TokenManager, SecurityUtils, token_manager, verify_password_reset_token, get_current_user
import os

logger = logging.getLogger(__name__)

# Create router
router = APIRouter()

# OAuth2 scheme for JWT authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

# JWT Configuration from environment
SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'your-secret-key')
ALGORITHM = "HS256"

# Pydantic models for request/response
class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str
    confirm_password: str
    
    @validator('username')
    def validate_username(cls, v):
        if len(v) < 3:
            raise ValueError('Username must be at least 3 characters long')
        if not v.replace('_', '').replace('-', '').isalnum():
            raise ValueError('Username can only contain letters, numbers, hyphens, and underscores')
        return v
    
    @validator('password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not any(c.islower() for c in v):
            raise ValueError('Password must contain at least one lowercase letter')
        if not any(c.isdigit() for c in v):
            raise ValueError('Password must contain at least one digit')
        if not any(c in '!@#$%^&*()_+-=[]{}|;:,.<>?' for c in v):
            raise ValueError('Password must contain at least one special character')
        return v
    
    @validator('confirm_password')
    def passwords_match(cls, v, values):
        if 'password' in values and v != values['password']:
            raise ValueError('Passwords do not match')
        return v

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: str
    email: str
    username: str
    role: str = "user"
    created_at: datetime
    last_login: Optional[datetime] = None
    is_active: bool = True
    profile_picture: Optional[str] = None
    permissions: list = []

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int
    user: UserResponse

class RefreshTokenRequest(BaseModel):
    refresh_token: str

class PasswordResetRequest(BaseModel):
    email: EmailStr

class PasswordResetConfirm(BaseModel):
    token: str
    new_password: str
    confirm_password: str
    
    @validator('new_password')
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not any(c.islower() for c in v):
            raise ValueError('Password must contain at least one lowercase letter')
        if not any(c.isdigit() for c in v):
            raise ValueError('Password must contain at least one digit')
        return v
    
    @validator('confirm_password')
    def passwords_match(cls, v, values):
        if 'new_password' in values and v != values['new_password']:
            raise ValueError('Passwords do not match')
        return v

class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str
    confirm_password: str

# Session tracking for enhanced security
active_sessions = {}  # In production, use Redis or database

def track_session(user_id: str, session_data: Dict[str, Any]):
    """Track active user sessions"""
    if user_id not in active_sessions:
        active_sessions[user_id] = []
    
    # Limit concurrent sessions (max 5)
    if len(active_sessions[user_id]) >= 5:
        active_sessions[user_id].pop(0)  # Remove oldest session
    
    active_sessions[user_id].append(session_data)

def invalidate_user_sessions(user_id: str):
    """Invalidate all user sessions"""
    if user_id in active_sessions:
        del active_sessions[user_id]

@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register_user(user_data: UserRegister, request: Request):
    """Register a new user with secure token generation"""
    try:
        # Check if user already exists
        existing_user = User.find_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists"
            )
        
        existing_username = User.find_by_username(user_data.username)
        if existing_username:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Username already taken"
            )
        
        # Hash password securely using User model method
        hashed_password = User.hash_password(user_data.password)
        
        # Create user
        user = User(
            email=user_data.email,
            password=None  # We'll set it manually to avoid double hashing
        )
        user.username = user_data.username
        user.password = hashed_password  # Set the already hashed password
        
        # Save user to database
        if not user.save():
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to create user"
            )
        
        # Prepare user data for token
        user_response_data = {
            "id": str(user._id),
            "email": user.email,
            "username": user.username,
            "role": user.role,
            "created_at": user.created_at,
            "last_login": user.last_login,
            "is_active": user.is_active,
            "permissions": getattr(user, 'permissions', [])
        }
        
        # Create tokens
        token_response = token_manager.create_token_response(
            str(user._id), 
            user_response_data
        )
        
        # Track session
        session_data = {
            "session_id": SecurityUtils.generate_session_id(),
            "ip_address": request.client.host,
            "user_agent": request.headers.get("user-agent", ""),
            "login_time": datetime.utcnow(),
            "last_activity": datetime.utcnow()
        }
        track_session(str(user._id), session_data)
        
        logger.info(f"User registered successfully: {user.email}")
        
        return TokenResponse(**token_response)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Registration error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Registration failed"
        )

@router.post("/login", response_model=TokenResponse)
async def login_user(user_data: UserLogin, request: Request):
    """Login user with secure token generation"""
    try:
        # Find user by email
        user = User.find_by_email(user_data.email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        # Check if user is active
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Account is disabled"
            )
        
        # Verify password using User model method
        if not User.verify_password(user_data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        
        # Update last login
        user.last_login = datetime.utcnow()
        user.save()
        
        # Prepare user data for token
        user_response_data = {
            "id": str(user._id),
            "email": user.email,
            "username": user.username,
            "role": user.role,
            "created_at": user.created_at,
            "last_login": user.last_login,
            "is_active": user.is_active,
            "permissions": getattr(user, 'permissions', [])
        }
        
        # Create tokens
        token_response = token_manager.create_token_response(
            str(user._id), 
            user_response_data
        )
        
        # Track session
        session_data = {
            "session_id": SecurityUtils.generate_session_id(),
            "ip_address": request.client.host,
            "user_agent": request.headers.get("user-agent", ""),
            "login_time": datetime.utcnow(),
            "last_activity": datetime.utcnow()
        }


        track_session(str(user._id), session_data)
        
        logger.info(f"User logged in successfully: {user.email}")
        
        return TokenResponse(**token_response)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Login failed"
        )

@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(token_request: RefreshTokenRequest):
    """Refresh access token using refresh token"""
    try:
        # Verify refresh token
        payload = token_manager.verify_token(token_request.refresh_token, "refresh")
        user_id = payload.get("sub")
        
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )
        
        # Get user data
        user = User.find_by_id(user_id)
        if not user or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found or inactive"
            )
        
        # Prepare user data for new token
        user_response_data = {
            "id": str(user._id),
            "email": user.email,
            "username": user.username,
            "role": user.role,
            "created_at": user.created_at,
            "last_login": user.last_login,
            "is_active": user.is_active,
            "permissions": getattr(user, 'permissions', [])
        }
        
        # Create new tokens
        token_response = token_manager.create_token_response(
            str(user._id), 
            user_response_data
        )
        
        logger.info(f"Token refreshed for user: {user.email}")
        
        return TokenResponse(**token_response)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Token refresh error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token refresh failed"
        )

@router.post("/logout")
async def logout_user(request: Request, current_user: str = Depends(get_current_user)):
    """Logout user and invalidate tokens"""
    try:
        # Invalidate user sessions
        invalidate_user_sessions(current_user)
        
        # In a production environment, you would:
        # 1. Add token to blacklist in Redis/Database
        # 2. Clear any server-side sessions
        # 3. Log the logout event
        
        logger.info(f"User logged out: {current_user}")
        
        return {"message": "Successfully logged out"}
        
    except Exception as e:
        logger.error(f"Logout error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Logout failed"
        )

@router.post("/logout-all")
async def logout_all_devices(current_user: str = Depends(get_current_user)):
    """Logout user from all devices"""
    try:
        # Invalidate all user sessions
        invalidate_user_sessions(current_user)
        
        # In production, you would also:
        # 1. Blacklist all tokens for this user
        # 2. Force re-authentication on all devices
        
        logger.info(f"User logged out from all devices: {current_user}")
        
        return {"message": "Successfully logged out from all devices"}
        
    except Exception as e:
        logger.error(f"Logout all devices error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Logout from all devices failed"
        )

# OAuth2 JWT Authentication dependency
async def get_current_user_oauth2(token: str = Depends(oauth2_scheme)):
    """
    Get current user from JWT token using OAuth2PasswordBearer
    
    This function validates the JWT token and returns the current user.
    Raises 401 if the token is invalid or missing.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Decode JWT token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    # Get user from database
    user = User.find_by_id(user_id)
    if user is None:
        raise credentials_exception
    
    return user

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user = Depends(get_current_user_oauth2)):
    """
    Get current user information using OAuth2PasswordBearer
    
    This endpoint returns the currently logged-in user's details (id, username, email).
    Uses JWT authentication with OAuth2PasswordBearer.
    Raises 401 if the token is invalid or missing.
    """
    return UserResponse(
        id=str(current_user._id),
        email=current_user.email,
        username=current_user.username,
        role=current_user.role,
        created_at=current_user.created_at,
        last_login=current_user.last_login,
        is_active=current_user.is_active,
        permissions=getattr(current_user, 'permissions', [])
    )

@router.get("/sessions")
async def get_active_sessions(current_user: str = Depends(get_current_user)):
    """Get user's active sessions"""
    try:
        sessions = active_sessions.get(current_user, [])
        return {"sessions": sessions}
        
    except Exception as e:
        logger.error(f"Get sessions error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get sessions"
        )

# OAuth2 JWT Authentication dependency
async def get_current_user_oauth2(token: str = Depends(oauth2_scheme)):
    """
    Get current user from JWT token using OAuth2PasswordBearer
    
    This function validates the JWT token and returns the current user.
    Raises 401 if the token is invalid or missing.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Decode JWT token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    # Get user from database
    user = User.find_by_id(user_id)
    if user is None:
        raise credentials_exception
    
    return user

@router.get("/me-oauth2", response_model=UserResponse)
async def get_current_user_info_oauth2(current_user = Depends(get_current_user_oauth2)):
    """
    Get current user information using OAuth2PasswordBearer
    
    This endpoint returns the currently logged-in user's details (id, username, email).
    Uses JWT authentication with OAuth2PasswordBearer.
    Raises 401 if the token is invalid or missing.
    """
    return UserResponse(
        id=str(current_user._id),
        email=current_user.email,
        username=current_user.username,
        role=current_user.role,
        created_at=current_user.created_at,
        last_login=current_user.last_login,
        is_active=current_user.is_active,
        permissions=getattr(current_user, 'permissions', [])
    )
