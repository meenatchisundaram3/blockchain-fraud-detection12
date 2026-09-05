from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api import deps
from app.core.database import get_db
from app.models.user import User
from app.models.task import AuditTask
from app.schemas.task import TaskStatusResponse, TaskListResponse

router = APIRouter()

@router.get("/active", response_model=TaskListResponse)
def get_user_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user)
) -> Any:
    """Retrieve recent background audit jobs submitted by the authenticated user."""
    tasks = db.query(AuditTask).filter(
        AuditTask.user_id == current_user.id
    ).order_by(AuditTask.created_at.desc()).limit(20).all()

    return {
        "total_count": len(tasks),
        "items": tasks
    }

@router.get("/{task_id}/status", response_model=TaskStatusResponse)
def get_task_status(
    task_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(deps.get_current_active_user)
) -> Any:
    """Poll asynchronous audit execution progress and forensic results."""
    task = db.query(AuditTask).filter(
        AuditTask.task_id == task_id,
        AuditTask.user_id == current_user.id
    ).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found."
        )

    return task
