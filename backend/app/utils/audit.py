from sqlalchemy.orm import Session
from typing import Optional, Any
import uuid

from app.models.admin import AuditLog

def log_action(
    db: Session,
    action: str,
    details: Optional[str] = None,
    user_id: Optional[uuid.UUID] = None,
    ip_address: Optional[str] = None
) -> AuditLog:
    """Log an event in the audit trail database table."""
    audit_entry = AuditLog(
        user_id=user_id,
        action=action,
        details=details,
        ip_address=ip_address
    )
    db.add(audit_entry)
    db.commit()
    db.refresh(audit_entry)
    return audit_entry
