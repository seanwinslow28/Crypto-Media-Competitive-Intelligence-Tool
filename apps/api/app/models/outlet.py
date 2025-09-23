from datetime import datetime
from sqlalchemy import Column, String, Boolean, DateTime, Text
from sqlalchemy.orm import relationship

from app.database import Base


class Outlet(Base):
    __tablename__ = "outlets"

    id = Column(String(50), primary_key=True)
    name = Column(String(200), nullable=False, unique=True, index=True)
    url = Column(String(500), nullable=False)
    feed_url = Column(String(500))
    sitemap_url = Column(String(500))
    robots_txt_url = Column(String(500))
    enabled = Column(Boolean, default=True, nullable=False)
    robots_rules = Column(Text)
    last_fetched = Column(DateTime)
    etag = Column(String(200))
    last_modified = Column(String(200))
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    articles = relationship("Article", back_populates="outlet", cascade="all, delete-orphan")
    daily_metrics = relationship("DailyMetric", back_populates="outlet", cascade="all, delete-orphan")