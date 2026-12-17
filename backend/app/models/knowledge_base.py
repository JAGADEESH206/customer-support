"""Knowledge base model for FAQ and solutions."""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime
from app.database.base import Base


class KnowledgeBase(Base):
    """Knowledge base model for storing solutions and FAQs."""

    __tablename__ = "knowledge_base"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    category = Column(String, nullable=True)
    tags = Column(String, nullable=True)  # JSON string of tags
    view_count = Column(Integer, default=0)
    helpful_count = Column(Integer, default=0)
    is_public = Column(Integer, default=1)  # 1 = public, 0 = private
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)