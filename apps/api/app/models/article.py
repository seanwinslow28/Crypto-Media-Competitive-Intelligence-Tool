from datetime import datetime
from sqlalchemy import Column, String, DateTime, Text, ForeignKey, JSON, Index
from sqlalchemy.orm import relationship

from app.database import Base


class Article(Base):
    __tablename__ = "articles"
    __table_args__ = (
        Index("ix_articles_outlet_published", "outlet_id", "published_at"),
        Index("ix_articles_url_hash", "url_hash"),
    )

    id = Column(String(50), primary_key=True)
    outlet_id = Column(String(50), ForeignKey("outlets.id"), nullable=False)
    url = Column(String(1000), nullable=False)
    url_hash = Column(String(64), nullable=False, unique=True)
    title = Column(String(500), nullable=False)
    author = Column(String(200))
    published_at = Column(DateTime, nullable=False, index=True)
    summary = Column(Text)
    content_snippet = Column(Text)
    topics = Column(JSON, default=list)
    social_metrics = Column(JSON, default=dict)
    ingested_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    outlet = relationship("Outlet", back_populates="articles")