# from fastapi import APIRouter, HTTPException, Depends, Response, Form
# from fastapi.security import OAuth2PasswordRequestForm
# from fastapi.responses import JSONResponse
# from pydantic import BaseModel, EmailStr
# import logging
# import smtplib
# from email.mime.text import MIMEText
# from email.mime.multipart import MIMEMultipart
# import os
# from datetime import datetime
# from typing import Optional

# from backend.services.auth_service import (
#     create_user, verify_user_otp, create_access_token, authenticate_user
# )
# from backend.services.database import get_db
# from backend.config import settings

# logger = logging.getLogger(__name__)
# router = APIRouter(prefix="/auth", tags=["Authentication"])

# # Pydantic Models
# class SignupRequest(BaseModel):
#     name: str
#     email: EmailStr
#     password: str

# class LoginRequest(BaseModel):
#     """Login request schema"""
#     email: EmailStr
#     password: str

# class VerifyOtpRequest(BaseModel):
#     email: EmailStr
#     otp: str

# class UserOut(BaseModel):
#     """User response model"""
#     _id: str
#     email: str
#     name: str
#     verified: Optional[bool] = False

# class LoginResponse(BaseModel):
#     """Login response schema"""
#     access_token: str
#     token_type: str = "bearer"
#     user: dict

# class SignupResponse(BaseModel):
#     """Signup response model"""
#     success: bool
#     message: str
#     otp_for_testing: Optional[str] = None  # Remove in production

# def send_email(to_email: str, subject: str, body: str) -> bool:
#     """Send email using SMTP configuration."""
#     try:
#         sender_email = settings.SMTP_SENDER_EMAIL
#         sender_password = settings.SMTP_SENDER_PASSWORD
#         smtp_server = settings.SMTP_SERVER or "smtp.gmail.com"
#         smtp_port = settings.SMTP_PORT or 587
        
#         if not all([sender_email, sender_password]):
#             logger.error("SMTP configuration is incomplete")
#             return False
            
#         message = MIMEMultipart()
#         message["From"] = sender_email
#         message["To"] = to_email
#         message["Subject"] = subject
#         message.attach(MIMEText(body, "plain"))
        
#         if smtp_port == 465:
#             # Use SSL
#             with smtplib.SMTP_SSL(smtp_server, smtp_port) as server:
#                 server.login(sender_email, sender_password)
#                 server.sendmail(sender_email, to_email, message.as_string())
#         else:
#             # Use TLS
#             with smtplib.SMTP(smtp_server, smtp_port) as server:
#                 server.starttls()
#                 server.login(sender_email, sender_password)
#                 server.sendmail(sender_email, to_email, message.as_string())
        
#         logger.info(f"Email sent successfully to {to_email}")
#         return True
#     except Exception as e:
#         logger.error(f"Failed to send email to {to_email}: {str(e)}")
#         return False

# @router.post("/signup", response_model=SignupResponse)
# async def signup(data: SignupRequest):
#     """User signup endpoint."""
#     logger.info(f"Signup attempt for email: {data.email}")
    
#     try:
#         user, otp = await create_user(data.name, data.email, data.password)
        
#         if not user:
#             raise HTTPException(
#                 status_code=400, 
#                 detail="Email already registered. Please log in."
#             )
        
#         # Send OTP email
#         subject = "Your ModelMate OTP Code"
#         body = f"Welcome to ModelMate!\n\nYour OTP code is: {otp}\n\nThis code will expire in 10 minutes."
        
#         email_sent = send_email(data.email, subject, body)
        
#         response_data = {
#             "success": True,
#             "message": "Account created successfully! Please check your email for the OTP code."
#         }
        
#         # Add OTP for testing in development
#         if not email_sent:
#             logger.error(f"Failed to send OTP email to {data.email}")
#             response_data["message"] = "Account created successfully. Please contact support for verification."
#             response_data["otp_for_testing"] = otp  # Remove this in production
        
#         return SignupResponse(**response_data)
        
#     except HTTPException:
#         raise
#     except Exception as e:
#         logger.error(f"Signup error for {data.email}: {str(e)}")
#         raise HTTPException(status_code=500, detail="Account creation failed")

# @router.post("/verify-otp", response_model=LoginResponse)
# async def verify_otp(data: VerifyOtpRequest):
#     """Verify OTP and complete registration."""
#     logger.info(f"OTP verification attempt for email: {data.email}")
    
#     try:
#         if await verify_user_otp(data.email, data.otp):
#             # Get the verified user
#             db = await get_db()
#             user = await db[settings.USERS_COLLECTION].find_one({
#                 "email": data.email.lower().strip()
#             })
            
#             if user:
#                 user_out = UserOut(
#                     _id=str(user["_id"]),
#                     email=user["email"],
#                     name=user["name"],
#                     verified=user.get("verified", True)
#                 )
                
#                 token = create_access_token(str(user["_id"]))
                
#                 return LoginResponse(
#                     success=True,
#                     message="Email verification successful!",
#                     token=token,
#                     user=user_out
#                 )
#             else:
#                 raise HTTPException(status_code=400, detail="User not found after verification")
#         else:
#             raise HTTPException(status_code=400, detail="Invalid or expired OTP")
            
#     except HTTPException:
#         raise
#     except Exception as e:
#         logger.error(f"OTP verification error: {str(e)}")
#         raise HTTPException(status_code=500, detail="Verification failed")

# @router.post("/login", response_model=LoginResponse)
# async def login(
#     form_data: OAuth2PasswordRequestForm = Depends()
# ) -> LoginResponse:
#     """Handle user login with form data"""
#     try:
#         logger.info(f"Attempting login for user: {form_data.username}")
        
#         # Authenticate user
#         user = await authenticate_user(form_data.username, form_data.password)
#         if not user:
#             raise HTTPException(
#                 status_code=401,
#                 detail="Incorrect email or password"
#             )
            
#         # Create access token
#         access_token = create_access_token(str(user["_id"]))

#         # Return response
#         return LoginResponse(
#             access_token=access_token,
#             user={
#                 "id": str(user["_id"]),
#                 "email": user["email"],
#                 "name": user.get("name", ""),
#                 "verified": user.get("verified", False)
#             }
#         )

#     except HTTPException:
#         raise
#     except Exception as e:
#         logger.error(f"Login error: {str(e)}")
#         raise HTTPException(
#             status_code=500,
#             detail="Error during login"
#         )

# @router.post("/logout")
# async def logout():
#     """User logout endpoint."""
#     response = JSONResponse(content={"success": True, "message": "Logged out successfully"})
#     response.delete_cookie("access_token")
#     return response

# @router.get("/me")
# async def get_current_user_info():
#     """Get current user information - placeholder for future implementation."""
#     return {"message": "User info endpoint - to be implemented"}


from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel, EmailStr
import logging

from backend.services.auth_service import (
    create_user,
    authenticate_user,
    create_access_token,
    verify_user_otp,
    get_current_user
)

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/auth", tags=["Authentication"])

# Request/Response Models
class SignupRequest(BaseModel):
    """Signup request validation"""
    name: str
    email: EmailStr
    password: str

class SignupResponse(BaseModel):
    """Signup response model"""
    message: str
    email: EmailStr
    name: str

class LoginResponse(BaseModel):
    """Login response schema"""
    access_token: str
    token_type: str = "bearer"
    user: dict

@router.post("/signup", response_model=SignupResponse, status_code=201)
async def signup(request: SignupRequest):
    """Handle user signup"""
    try:
        logger.info(f"Processing signup request for email: {request.email}")
        
        # Create user and generate OTP
        user, otp = await create_user(
            name=request.name,
            email=request.email,
            password=request.password
        )
        
        # Send verification email with OTP
        # Note: Implement email sending here or use a background task
        
        return SignupResponse(
            message="Signup successful. Please check your email for verification code.",
            email=request.email,
            name=request.name
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Signup error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error processing signup request"
        )

@router.post("/login", response_model=LoginResponse)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    """Handle user login"""
    try:
        logger.info(f"Attempting login for user: {form_data.username}")
        
        user = await authenticate_user(form_data.username, form_data.password)
        
        if not user:
            raise HTTPException(
                status_code=401,
                detail="Incorrect email or password"
            )

        access_token = create_access_token(str(user["_id"]))
        
        return LoginResponse(
            access_token=access_token,
            token_type="bearer",
            user={
                "id": str(user["_id"]),
                "name": user.get("name", ""),
                "email": user["email"]
            }
        )
        
    except HTTPException:
        logger.error("Login failed:", exc_info=True)
        raise
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error during login"
        )

@router.get("/me")
async def get_user_profile(current_user: dict = Depends(get_current_user)):
    """Get current user profile"""
    return current_user