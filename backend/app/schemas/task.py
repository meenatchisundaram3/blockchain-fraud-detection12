from pydantic import BaseModel, ConfigDict
from typing import Optional, Dict, Any, List
from datetime import datetime

class TaskSubmitResponse(BaseModel):
    task_id: str
    status: str
    task_type: str
    target_address: str
    poll_url: str
    message: str

class TaskStatusResponse(BaseModel):
    task_id: str
    task_type: str
    target_address: str
    status: str
    progress: int
    result: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None
    created_at: datetime
    completed_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)

class TaskListResponse(BaseModel):
    total_count: int
    items: List[TaskStatusResponse]
