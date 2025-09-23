import hashlib
import asyncio
from datetime import datetime
from typing import List, Optional, Dict, Any
import feedparser
import httpx
from urllib.parse import urljoin
import logging

logger = logging.getLogger(__name__)


class FeedParser:
    def __init__(self, throttle_ms: int = 1000):
        self.throttle_ms = throttle_ms
        self.client = httpx.AsyncClient(
            timeout=30.0,
            headers={
                "User-Agent": "CryptoMediaIntel/1.0 (Feed Reader; +https://github.com/yourusername/crypto-intel)"
            }
        )

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.client.aclose()

    def _hash_url(self, url: str) -> str:
        return hashlib.sha256(url.encode()).hexdigest()

    async def fetch_feed(
        self,
        feed_url: str,
        etag: Optional[str] = None,
        last_modified: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Fetch RSS feed with caching support via ETag and Last-Modified headers.
        """
        headers = {}
        if etag:
            headers["If-None-Match"] = etag
        if last_modified:
            headers["If-Modified-Since"] = last_modified

        try:
            await asyncio.sleep(self.throttle_ms / 1000)

            response = await self.client.get(feed_url, headers=headers)

            if response.status_code == 304:
                logger.info(f"Feed not modified: {feed_url}")
                return {"not_modified": True}

            response.raise_for_status()

            feed = feedparser.parse(response.text)

            result = {
                "not_modified": False,
                "etag": response.headers.get("ETag"),
                "last_modified": response.headers.get("Last-Modified"),
                "entries": []
            }

            for entry in feed.entries:
                article = self._parse_entry(entry, feed_url)
                if article:
                    result["entries"].append(article)

            logger.info(f"Fetched {len(result['entries'])} articles from {feed_url}")
            return result

        except httpx.HTTPError as e:
            logger.error(f"HTTP error fetching {feed_url}: {e}")
            return {"error": str(e), "entries": []}
        except Exception as e:
            logger.error(f"Error parsing feed {feed_url}: {e}")
            return {"error": str(e), "entries": []}

    def _parse_entry(self, entry: Any, feed_url: str) -> Optional[Dict[str, Any]]:
        """
        Parse a feed entry into a standardized article format.
        """
        try:
            url = entry.get("link", "")
            if not url:
                return None

            published = None
            if hasattr(entry, "published_parsed") and entry.published_parsed:
                published = datetime(*entry.published_parsed[:6])
            elif hasattr(entry, "updated_parsed") and entry.updated_parsed:
                published = datetime(*entry.updated_parsed[:6])
            else:
                published = datetime.utcnow()

            return {
                "url": url,
                "url_hash": self._hash_url(url),
                "title": entry.get("title", "Untitled"),
                "author": entry.get("author", ""),
                "published_at": published.isoformat(),
                "summary": entry.get("summary", "")[:1000],
                "tags": [tag.term for tag in entry.get("tags", [])]
            }
        except Exception as e:
            logger.warning(f"Error parsing entry: {e}")
            return None

    async def fetch_multiple_feeds(
        self,
        outlets: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Fetch multiple feeds concurrently with throttling.
        """
        results = {}

        for outlet in outlets:
            if not outlet.get("enabled") or not outlet.get("feed_url"):
                continue

            result = await self.fetch_feed(
                outlet["feed_url"],
                outlet.get("etag"),
                outlet.get("last_modified")
            )

            results[outlet["id"]] = {
                "outlet_id": outlet["id"],
                "outlet_name": outlet["name"],
                **result
            }

        return results