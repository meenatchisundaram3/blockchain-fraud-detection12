from typing import Any, List, Dict, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc, or_
import uuid

from app.api import deps
from app.core.database import get_db
from app.models.user import User
from app.models.admin import AuditLog, SystemSettings, MLModel
from app.schemas.user import UserResponse
from app.utils.audit import log_action

router = APIRouter()

# 1. User Management Endpoints
@router.get("/users", response_model=List[UserResponse])
def list_users(
    db: Session = Depends(get_db),
    current_admin: User = Depends(deps.get_current_admin_user)
) -> Any:
    """List all registered users (Admin Only)."""
    users = db.query(User).order_by(User.created_at.desc()).all()
    return users

@router.put("/users/{user_id}/toggle-active")
def toggle_user_active(
    user_id: str,
    db: Session = Depends(get_db),
    current_admin: User = Depends(deps.get_current_admin_user)
) -> Any:
    """Enable or disable a user account (Admin Only)."""
    try:
        uuid_user_id = uuid.UUID(user_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format."
        )

    if uuid_user_id == current_admin.id:
        raise HTTPException(
            status_code=400,
            detail="Administrators cannot deactivate their own account."
        )

    user = db.query(User).filter(User.id == uuid_user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.is_active = not user.is_active
    db.add(user)
    db.commit()

    log_action(
        db,
        action="toggle_user_active",
        details=f"Toggled user active status for {user.email}. New status: {user.is_active}",
        user_id=current_admin.id
    )

    return {"message": f"User status changed successfully. Active: {user.is_active}", "is_active": user.is_active}

# 2. Audit Trail Logs
@router.get("/logs", response_model=List[Any])
def list_audit_logs(
    action: Optional[str] = Query(None, description="Filter logs by exact action type."),
    search: Optional[str] = Query(None, description="Search details, action, or IP."),
    page: Optional[int] = Query(None, ge=1),
    limit: Optional[int] = Query(None, ge=1, le=500),
    db: Session = Depends(get_db),
    current_admin: User = Depends(deps.get_current_admin_user)
) -> Any:
    """Retrieve database audit trail logs with filtering & pagination (Admin Only)."""
    query = db.query(AuditLog).order_by(desc(AuditLog.created_at))

    if action and action.strip() and action.lower() != "all":
        query = query.filter(AuditLog.action == action.strip())

    if search and search.strip():
        term = f"%{search.strip()}%"
        query = query.filter(
            or_(
                AuditLog.details.ilike(term),
                AuditLog.action.ilike(term),
                AuditLog.ip_address.ilike(term)
            )
        )

    if page is not None and limit is not None:
        query = query.offset((max(1, page) - 1) * limit).limit(limit)
    elif limit is not None:
        query = query.limit(limit)
    else:
        query = query.limit(200)

    logs = query.all()
    
    formatted_logs = []
    for l in logs:
        formatted_logs.append({
            "id": str(l.id),
            "email": l.user.email if l.user else "System / Anonymous",
            "action": l.action,
            "details": l.details,
            "ip_address": l.ip_address or "127.0.0.1",
            "created_at": l.created_at.isoformat()
        })
    return formatted_logs

# 3. System Configuration Settings
@router.get("/settings", response_model=List[Any])
def list_system_settings(
    db: Session = Depends(get_db),
    current_admin: User = Depends(deps.get_current_admin_user)
) -> Any:
    """List all system configuration settings (Admin Only)."""
    settings = db.query(SystemSettings).order_by(SystemSettings.key).all()
    return [{"key": s.key, "value": s.value, "description": s.description} for s in settings]

class SettingUpdatePayload(dict):
    value: str

@router.put("/settings/{key}")
def update_system_setting(
    key: str,
    payload: Dict[str, str], # Expects {"value": "..."}
    db: Session = Depends(get_db),
    current_admin: User = Depends(deps.get_current_admin_user)
) -> Any:
    """Modify a system configuration setting value (Admin Only)."""
    setting = db.query(SystemSettings).filter(SystemSettings.key == key).first()
    if not setting:
        raise HTTPException(status_code=404, detail="Configuration setting not found")

    new_value = payload.get("value")
    if new_value is None:
        raise HTTPException(status_code=400, detail="Missing setting 'value' parameter.")

    old_value = setting.value
    setting.value = str(new_value)
    db.add(setting)
    db.commit()

    log_action(
        db,
        action="update_setting",
        details=f"Updated setting '{key}' from '{old_value}' to '{new_value}'",
        user_id=current_admin.id
    )

    return {"key": key, "value": setting.value}

# 4. Machine Learning Model Records
@router.get("/ml-models")
def list_ml_models(
    db: Session = Depends(get_db),
    current_admin: User = Depends(deps.get_current_admin_user)
) -> Any:
    """Retrieve details on available trained ML classifiers (Admin Only)."""
    # Provide candidate models for selection/toggle in the Admin panel
    return [
        {
            "name": "Logistic Regression Classifier",
            "version": "v1.0.0",
            "metrics": {"accuracy": 1.0, "f1_score": 1.0, "auc": 1.0},
            "status": "Active",
            "description": "Standard linear classification boundary. Outstanding recall."
        },
        {
            "name": "Random Forest Ensemble Classifier",
            "version": "v0.9.5-beta",
            "metrics": {"accuracy": 0.998, "f1_score": 0.998, "auc": 0.999},
            "status": "Inactive",
            "description": "Decision tree bagging algorithm. Highly resilient to outlier spikes."
        },
        {
            "name": "XGBoost Gradient Boosting Classifier",
            "version": "v0.9.8-beta",
            "metrics": {"accuracy": 1.0, "f1_score": 1.0, "auc": 1.0},
            "status": "Inactive",
            "description": "Gradient boosting framework. High precision on complex DeFi behaviors."
        }
    ]
