from datetime import datetime, date
from sqlalchemy import Column, String, Integer, Date, DateTime, JSON, ForeignKey, Float, UniqueConstraint
from sqlalchemy.orm import relationship

from app.database import Base


class DailyMetric(Base):
    __tablename__ = "daily_metrics"
    __table_args__ = (
        UniqueConstraint("outlet_id", "date", name="uq_outlet_date"),
    )

    id = Column(String(50), primary_key=True)
    outlet_id = Column(String(50), ForeignKey("outlets.id"), nullable=False)
    date = Column(Date, nullable=False, index=True)
    article_count = Column(Integer, default=0)
    topic_counts = Column(JSON, default=dict)
    avg_article_length = Column(Integer)
    total_social_engagement = Column(Integer, default=0)
    calculated_at = Column(DateTime, default=datetime.utcnow)

    outlet = relationship("Outlet", back_populates="daily_metrics")


class TopicMetric(Base):
    __tablename__ = "topic_metrics"
    __table_args__ = (
        UniqueConstraint("topic", "date", name="uq_topic_date"),
    )

    id = Column(String(50), primary_key=True)
    topic = Column(String(100), nullable=False, index=True)
    date = Column(Date, nullable=False, index=True)
    total_articles = Column(Integer, default=0)
    outlet_breakdown = Column(JSON, default=dict)
    share_of_voice = Column(JSON, default=dict)
    trending_score = Column(Float, default=0.0)
    calculated_at = Column(DateTime, default=datetime.utcnow)