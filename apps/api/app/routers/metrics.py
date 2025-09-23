from datetime import datetime, timedelta, date
from typing import List, Optional
from fastapi import APIRouter, Query, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent.parent.parent / "packages"))

from app.database import get_db
from app.models import Article, DailyMetric, TopicMetric, Outlet
from analytics.metrics_engine import MetricsEngine

router = APIRouter()


@router.get("/frequency")
async def get_publication_frequency(
    outlet: Optional[str] = Query(None, description="Filter by outlet name"),
    days: int = Query(7, description="Number of days to look back"),
    db: AsyncSession = Depends(get_db)
):
    """Get publication frequency metrics."""
    engine = MetricsEngine()
    cutoff_date = date.today() - timedelta(days=days)

    query = select(DailyMetric).where(DailyMetric.date >= cutoff_date)
    if outlet:
        query = query.join(Outlet).where(Outlet.name == outlet)

    result = await db.execute(query)
    daily_metrics = result.scalars().all()

    if not daily_metrics:
        return {
            "outlet": outlet or "all",
            "period": f"last_{days}_days",
            "data": [],
            "message": "No metrics data available. Run ingestion first.",
        }

    metrics_data = [m.__dict__ for m in daily_metrics]
    trends = engine.get_frequency_trends(metrics_data, days)

    return {
        "outlet": outlet or "all",
        "period": f"last_{days}_days",
        "data": trends,
    }


@router.get("/share-of-voice")
async def get_share_of_voice(
    topic: Optional[str] = Query(None, description="Filter by topic"),
    days: int = Query(7, description="Number of days to look back"),
    db: AsyncSession = Depends(get_db)
):
    """Get share of voice metrics by topic."""
    engine = MetricsEngine()
    cutoff_date = datetime.utcnow() - timedelta(days=days)

    query = select(Article).where(Article.published_at >= cutoff_date)
    result = await db.execute(query)
    articles = result.scalars().all()

    if not articles:
        return {
            "topic": topic or "all",
            "period": f"last_{days}_days",
            "data": {},
            "message": "No article data available. Run ingestion first.",
        }

    articles_data = [a.__dict__ for a in articles]
    sov = engine.calculate_share_of_voice(articles_data, topic)

    return {
        "topic": topic or "all",
        "period": f"last_{days}_days",
        "data": sov,
    }


@router.get("/topics/trending")
async def get_trending_topics(
    limit: int = Query(10, ge=1, le=50, description="Number of topics to return"),
    db: AsyncSession = Depends(get_db)
):
    """Get trending topics leaderboard."""
    query = select(TopicMetric).where(
        TopicMetric.date == date.today()
    ).order_by(TopicMetric.trending_score.desc()).limit(limit)

    result = await db.execute(query)
    topic_metrics = result.scalars().all()

    if not topic_metrics:
        engine = MetricsEngine()
        cutoff_date = datetime.utcnow() - timedelta(days=7)

        articles_query = select(Article).where(Article.published_at >= cutoff_date)
        articles_result = await db.execute(articles_query)
        articles = articles_result.scalars().all()

        if not articles:
            return {
                "limit": limit,
                "period": "last_7_days",
                "topics": [],
                "message": "No article data available. Run ingestion first.",
            }

        articles_data = [a.__dict__ for a in articles]
        topic_metrics_data = engine.calculate_topic_metrics(articles_data)

        for metric in topic_metrics_data[:limit]:
            db.add(TopicMetric(**metric))
        await db.commit()

        topic_metrics = topic_metrics_data[:limit]

    topics = [
        {
            "topic": tm.topic if hasattr(tm, 'topic') else tm.get('topic'),
            "trending_score": tm.trending_score if hasattr(tm, 'trending_score') else tm.get('trending_score'),
            "total_articles": tm.total_articles if hasattr(tm, 'total_articles') else tm.get('total_articles'),
            "share_of_voice": tm.share_of_voice if hasattr(tm, 'share_of_voice') else tm.get('share_of_voice')
        }
        for tm in topic_metrics
    ]

    return {
        "limit": limit,
        "period": "last_7_days",
        "topics": topics,
    }