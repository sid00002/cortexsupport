from sqlalchemy import Column, ForeignKey, Text, Enum, DateTime, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid
import enum

from app.db.base import Base


class SenderType(str, enum.Enum):
    USER = "user"
    AGENT = "agent"
    AI = "ai"
    SYSTEM = "system"


class Message(Base):
    __tablename__ = "messages"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    ticket_id = Column(UUID(as_uuid=True), ForeignKey("tickets.id", ondelete="CASCADE"))
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    agent_id = Column(UUID(as_uuid=True), ForeignKey("agents.id", ondelete="SET NULL"), nullable=True)

    sender_type = Column(Enum(SenderType), nullable=False)
    content = Column(Text, nullable=False)
    is_ai_generated = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    ticket = relationship("Ticket", back_populates="messages", lazy="selectin")
    user = relationship("User", back_populates="messages", lazy="selectin")
    agent = relationship("Agent", back_populates="messages", lazy="selectin")

    def __repr__(self):
        return f"<Message(ticket={self.ticket_id}, sender={self.sender_type})>"
