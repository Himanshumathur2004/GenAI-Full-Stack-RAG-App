from fastapi import APIRouter, HTTPException, Response
from app.database import users
from app.auth import hash_password, verify_password, create_token
from app.models import User
import re

router = APIRouter()

def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password: str) -> tuple[bool, str]:
    """Validate password strength"""
    if len(password) < 6:
        return False, "Password must be at least 6 characters long"
    if len(password) > 72:
        return False, "Password must be less than 72 characters"
    # Could add more complexity requirements here
    return True, ""

@router.post("/register")
def register(user: User):
    # Validate email format
    if not validate_email(user.email):
        raise HTTPException(status_code=400, detail="Invalid email format")
    
    # Validate password strength
    is_valid, error_msg = validate_password(user.password)
    if not is_valid:
        raise HTTPException(status_code=400, detail=error_msg)
    
    # Check if user already exists
    existing_user = users.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create new user
    users.insert_one({
        "email": user.email,
        "password": hash_password(user.password)
    })
    return {"msg": "Registration successful", "email": user.email}

@router.post("/login")
def login(user: User, response: Response):
    # Validate email format
    if not validate_email(user.email):
        raise HTTPException(status_code=400, detail="Invalid email format")
    
    # Find user
    u = users.find_one({"email": user.email})
    if not u:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    # Verify password
    if not verify_password(user.password, u["password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    # Create token
    token = create_token({"email": user.email})
    
    # Set secure HTTP-only cookie
    response.set_cookie(
        key="auth_token",
        value=token,
        httponly=True,  # Prevents JavaScript access (XSS protection)
        secure=False,  # Set to True in production with HTTPS
        samesite="lax",  # CSRF protection
        max_age=86400,  # 24 hours in seconds
    )
    
    # Also set user email cookie (not sensitive, can be read by JS)
    response.set_cookie(
        key="user_email",
        value=user.email,
        httponly=False,
        secure=False,
        samesite="lax",
        max_age=86400,
    )
    
    return {"token": token, "email": user.email, "msg": "Login successful"}

@router.post("/logout")
def logout(response: Response):
    # Clear cookies
    response.delete_cookie("auth_token")
    response.delete_cookie("user_email")
    return {"msg": "Logged out successfully"}
