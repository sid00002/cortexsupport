from sqlalchemy import Column, String, Enum, ForeignKey, DateTime, Float, Boolean, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
import enum

from app.db.base import Base


class TicketStatus(str, enum.Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    ESCALATED = "escalated"
    CLOSED = "closed"


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    subject = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    category = Column(String(50), nullable=True)
    status = Column(Enum(TicketStatus), default=TicketStatus.OPEN)
    confidence = Column(Float, nullable=True)
    is_ai_handled = Column(Boolean, default=False)

    created_by_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"))
    assigned_agent_id = Column(UUID(as_uuid=True), ForeignKey("agents.id", ondelete="SET NULL"))

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    created_by = relationship("User", back_populates="tickets", lazy="selectin")
    assigned_agent = relationship("Agent", back_populates="tickets", lazy="selectin")
    messages = relationship("Message", back_populates="ticket", lazy="selectin", cascade="all, delete")

    def __repr__(self):
        return f"<Ticket(subject={self.subject}, status={self.status}, ai_handled={self.is_ai_handled})>"
