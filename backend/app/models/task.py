import uuid
from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Text, func, UUID, JSON
from sqlalchemy.orm import relationship

from app.core.database import Base

class AuditTask(Base):
    __tablename__ = "audit_tasks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    task_id = Column(String, unique=True, index=True, nullable=False)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    task_type = Column(String, nullable=False)  # "token_audit", "wallet_audit"
    target_address = Column(String, nullable=False)
    status = Column(String, default="PENDING", nullable=False)  # "PENDING", "PROCESSING", "SUCCESS", "FAILURE"
    progress = Column(Integer, default=0, nullable=False)
    result = Column(JSON, nullable=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    completed_at = Column(DateTime(timezone=True), nullable=True)

    user = relationship("User", backref="audit_tasks")
