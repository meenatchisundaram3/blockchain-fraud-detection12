import uuid
from sqlalchemy import Column, String, Float, DateTime, ForeignKey, func, UUID
from sqlalchemy.orm import relationship

from app.core.database import Base

class Report(Base):
    __tablename__ = "reports"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    type = Column(String, nullable=False)  # "token" or "wallet"
    target_address = Column(String, nullable=False, index=True)
    risk_score = Column(Float, nullable=False)
    file_path_pdf = Column(String, nullable=True)
    file_path_csv = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    user = relationship("User", back_populates="reports")
