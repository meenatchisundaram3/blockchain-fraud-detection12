from datetime import timedelta
from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status, Request
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.api import deps
from app.core import security
from app.core.config import settings
from app.models.user import User
from app.schemas.user import (
    UserCreate,
    UserResponse,
    TokenSchema,
    PasswordChange,
    ForgotPassword,
    UserUpdate
)
from app.utils.audit import log_action

router = APIRouter()

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register_user(
    *,
    db: Session = Depends(deps.get_db),
    user_in: UserCreate,
    request: Request
) -> Any:
    """Create a new user registration account."""
    user = db.query(User).filter(User.email == user_in.email).first()
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )
    
    hashed_password = security.get_password_hash(user_in.password)
    db_user = User(
        email=user_in.email,
        hashed_password=hashed_password,
        full_name=user_in.full_name,
        role="user",  # Default registration role is user
        is_active=True
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    log_action(
        db,
        action="user_register",
        details=f"Registered account: {db_user.email}",
        user_id=db_user.id,
        ip_address=request.client.host if request.client else None
    )
    
    return db_user

@router.post("/login", response_model=TokenSchema)
def login_access_token(
    db: Session = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends(),
    request: Request = None
) -> Any:
    """OAuth2 compatible token login, retrieve a JWT access token for future requests."""
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not security.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Incorrect email or password"
        )
    elif not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user account"
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = security.create_access_token(
        user.id, expires_delta=access_token_expires
    )
    
    log_action(
        db,
        action="user_login",
        details="Logged in successfully (OAuth2 Form Flow)",
        user_id=user.id,
        ip_address=request.client.host if request and request.client else None
    )
    
    return {
        "access_token": token,
        "token_type": "bearer",
    }

@router.post("/login/json", response_model=TokenSchema)
def login_json_access_token(
    *,
    db: Session = Depends(deps.get_db),
    login_data: UserCreate,  # Reuse email/password validation
    request: Request
) -> Any:
    """Alternative JSON-body login endpoint for frontend convenience."""
    user = db.query(User).filter(User.email == login_data.email).first()
    if not user or not security.verify_password(login_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Incorrect email or password"
        )
    elif not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Inactive user account"
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = security.create_access_token(
        user.id, expires_delta=access_token_expires
    )
    
    log_action(
        db,
        action="user_login_json",
        details="Logged in successfully (JSON Flow)",
        user_id=user.id,
        ip_address=request.client.host if request.client else None
    )
    
    return {
        "access_token": token,
        "token_type": "bearer",
    }

@router.get("/profile", response_model=UserResponse)
def read_user_profile(
    current_user: User = Depends(deps.get_current_active_user),
) -> Any:
    """Get profile information for the authenticated current user."""
    return current_user

@router.post("/change-password", response_model=UserResponse)
def change_password(
    *,
    db: Session = Depends(deps.get_db),
    password_data: PasswordChange,
    current_user: User = Depends(deps.get_current_active_user),
    request: Request
) -> Any:
    """Change the password for the current user."""
    if not security.verify_password(password_data.old_password, current_user.hashed_password):
        raise HTTPException(
            status_code=400,
            detail="Incorrect current password"
        )
    
    current_user.hashed_password = security.get_password_hash(password_data.new_password)
    db.add(current_user)
    db.commit()
    db.refresh(current_user)
    
    log_action(
        db,
        action="change_password",
        details="Changed user password",
        user_id=current_user.id,
        ip_address=request.client.host if request.client else None
    )
    
    return current_user

@router.post("/forgot-password")
def forgot_password(
    *,
    db: Session = Depends(deps.get_db),
    forgot_in: ForgotPassword,
    request: Request
) -> Any:
    """Simulate a forgot-password flow. Logs a recovery link to the backend console."""
    user = db.query(User).filter(User.email == forgot_in.email).first()
    if not user:
        # Prevent enum user enumeration attacks: return success anyway
        return {"message": "If this email is registered, a recovery link has been generated."}
    
    # Generate token (reusing JWT for standard simplicity)
    reset_token = security.create_access_token(user.id, expires_delta=timedelta(hours=1))
    
    # Write to standard logs
    import logging
    sys_logger = logging.getLogger("backend.auth")
    sys_logger.warning(
        f"\n===================================================\n"
        f"PASSWORD RESET REQUESTED:\n"
        f"User: {user.email}\n"
        f"Token: {reset_token}\n"
        f"Mock Link: http://localhost:5173/reset-password?token={reset_token}\n"
        f"===================================================\n"
    )
    
    log_action(
        db,
        action="forgot_password",
        details=f"Requested password recovery for {user.email}",
        user_id=user.id,
        ip_address=request.client.host if request.client else None
    )
    
    return {"message": "If this email is registered, a recovery link has been generated."}
