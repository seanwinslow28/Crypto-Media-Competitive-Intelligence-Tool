from datetime import datetime
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import uuid
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent.parent.parent.parent / "packages"))

from app.database import get_db
from app.models import Outlet, Article
from app.schemas.ingestion import IngestRequest, IngestResponse
from scrapers import FeedParser, RobotsChecker, SitemapParser
from analytics.topic_classifier import TopicClassifier

router = APIRouter()


@router.post("/ingest/feeds", response_model=IngestResponse)
async def ingest_feeds(
    request: IngestRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    """
    Trigger feed ingestion for specified outlets or all enabled outlets.
    """
    query = select(Outlet).where(Outlet.enabled == True)
    if request.outlet_ids:
        query = query.where(Outlet.id.in_(request.outlet_ids))

    result = await db.execute(query)
    outlets = result.scalars().all()

    if not outlets:
        raise HTTPException(status_code=404, detail="No enabled outlets found")

    background_tasks.add_task(
        process_feeds,
        [o.__dict__ for o in outlets],
        db
    )

    return IngestResponse(
        status="started",
        message=f"Started ingestion for {len(outlets)} outlet(s)",
        outlet_count=len(outlets)
    )


async def process_feeds(outlets: List[dict], db: AsyncSession):
    """
    Background task to process RSS feeds.
    """
    classifier = TopicClassifier()
    total_articles = 0

    async with FeedParser() as parser:
        results = await parser.fetch_multiple_feeds(outlets)

        for outlet_id, result in results.items():
            if result.get("not_modified"):
                continue

            if "error" in result:
                continue

            outlet = await db.get(Outlet, outlet_id)
            if not outlet:
                continue

            outlet.etag = result.get("etag")
            outlet.last_modified = result.get("last_modified")
            outlet.last_fetched = datetime.utcnow()

            for entry in result.get("entries", []):
                existing = await db.execute(
                    select(Article).where(Article.url_hash == entry["url_hash"])
                )
                if existing.scalar_one_or_none():
                    continue

                topics = classifier.classify_article(entry)

                article = Article(
                    id=str(uuid.uuid4()),
                    outlet_id=outlet_id,
                    url=entry["url"],
                    url_hash=entry["url_hash"],
                    title=entry["title"],
                    author=entry.get("author"),
                    published_at=datetime.fromisoformat(entry["published_at"]),
                    summary=entry.get("summary"),
                    topics=topics
                )

                db.add(article)
                total_articles += 1

        await db.commit()

    print(f"Ingested {total_articles} new articles")


@router.post("/ingest/sitemaps")
async def ingest_sitemaps(
    request: IngestRequest,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    """
    Trigger sitemap ingestion for specified outlets.
    """
    query = select(Outlet).where(
        Outlet.enabled == True,
        Outlet.sitemap_url.isnot(None)
    )
    if request.outlet_ids:
        query = query.where(Outlet.id.in_(request.outlet_ids))

    result = await db.execute(query)
    outlets = result.scalars().all()

    if not outlets:
        raise HTTPException(status_code=404, detail="No outlets with sitemaps found")

    background_tasks.add_task(
        process_sitemaps,
        [o.__dict__ for o in outlets],
        db
    )

    return IngestResponse(
        status="started",
        message=f"Started sitemap ingestion for {len(outlets)} outlet(s)",
        outlet_count=len(outlets)
    )


async def process_sitemaps(outlets: List[dict], db: AsyncSession):
    """
    Background task to process sitemaps.
    """
    async with RobotsChecker() as robots:
        async with SitemapParser(robots_checker=robots) as parser:
            for outlet in outlets:
                if not outlet.get("sitemap_url"):
                    continue

                urls = await parser.fetch_sitemap(outlet["sitemap_url"])
                print(f"Found {len(urls)} URLs in sitemap for {outlet['name']}")

    await db.commit()