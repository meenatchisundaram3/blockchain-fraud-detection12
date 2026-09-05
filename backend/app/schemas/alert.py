from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from uuid import UUID
from datetime import datetime

class AlertResponse(BaseModel):
    id: UUID
    token_address: str
    token_name: str
    token_symbol: str
    old_risk_score: float
    new_risk_score: float
    score_delta: float
    severity: str
    message: str
    is_read: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class AlertListResponse(BaseModel):
    unread_count: int
    total_count: int
    items: List[AlertResponse]

class AlertScanResponse(BaseModel):
    scanned_count: int
    alerts_generated: int
    details: List[AlertResponse]
