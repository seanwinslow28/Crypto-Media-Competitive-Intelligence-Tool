import xml.etree.ElementTree as ET
from datetime import datetime
from typing import List, Dict, Any, Optional
import httpx
import asyncio
import logging
from urllib.parse import urlparse

logger = logging.getLogger(__name__)


class SitemapParser:
    def __init__(self, robots_checker=None, throttle_ms: int = 1000):
        self.throttle_ms = throttle_ms
        self.robots_checker = robots_checker
        self.client = httpx.AsyncClient(
            timeout=30.0,
            headers={
                "User-Agent": "CryptoMediaIntel/1.0 (Sitemap Reader; +https://github.com/yourusername/crypto-intel)"
            }
        )

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.client.aclose()

    async def fetch_sitemap(self, sitemap_url: str) -> List[Dict[str, Any]]:
        """
        Fetch and parse sitemap XML, respecting robots.txt if checker provided.
        """
        if self.robots_checker:
            parsed = urlparse(sitemap_url)
            base_url = f"{parsed.scheme}://{parsed.netloc}"
            check_result = await self.robots_checker.check_and_fetch(sitemap_url, base_url)

            if not check_result["allowed"]:
                logger.warning(f"Sitemap fetch disallowed by robots.txt: {sitemap_url}")
                return []

        try:
            await asyncio.sleep(self.throttle_ms / 1000)

            response = await self.client.get(sitemap_url)
            response.raise_for_status()

            return self._parse_sitemap_xml(response.text)

        except httpx.HTTPError as e:
            logger.error(f"HTTP error fetching sitemap {sitemap_url}: {e}")
            return []
        except Exception as e:
            logger.error(f"Error parsing sitemap {sitemap_url}: {e}")
            return []

    def _parse_sitemap_xml(self, xml_content: str) -> List[Dict[str, Any]]:
        """
        Parse sitemap XML content.
        """
        urls = []

        try:
            root = ET.fromstring(xml_content)

            namespaces = {
                "": "http://www.sitemaps.org/schemas/sitemap/0.9",
                "news": "http://www.google.com/schemas/sitemap-news/0.9"
            }

            for url_elem in root.findall(".//url", namespaces):
                url_data = self._parse_url_element(url_elem, namespaces)
                if url_data:
                    urls.append(url_data)

            for sitemap_elem in root.findall(".//sitemap", namespaces):
                loc = sitemap_elem.find("loc", namespaces)
                if loc is not None and loc.text:
                    logger.info(f"Found nested sitemap: {loc.text}")

            logger.info(f"Parsed {len(urls)} URLs from sitemap")
            return urls

        except ET.ParseError as e:
            logger.error(f"XML parse error: {e}")
            return []

    def _parse_url_element(self, url_elem, namespaces) -> Optional[Dict[str, Any]]:
        """
        Parse individual URL element from sitemap.
        """
        loc = url_elem.find("loc", namespaces)
        if loc is None or not loc.text:
            return None

        lastmod = url_elem.find("lastmod", namespaces)
        changefreq = url_elem.find("changefreq", namespaces)
        priority = url_elem.find("priority", namespaces)

        news = url_elem.find("news:news", namespaces)
        news_data = {}
        if news is not None:
            publication = news.find("news:publication", namespaces)
            if publication is not None:
                name = publication.find("news:name", namespaces)
                if name is not None:
                    news_data["publication"] = name.text

            pub_date = news.find("news:publication_date", namespaces)
            if pub_date is not None:
                news_data["publication_date"] = pub_date.text

            title = news.find("news:title", namespaces)
            if title is not None:
                news_data["title"] = title.text

        modified_at = None
        if lastmod and lastmod.text:
            try:
                modified_at = datetime.fromisoformat(lastmod.text.replace("Z", "+00:00"))
            except:
                pass

        return {
            "url": loc.text,
            "lastmod": modified_at.isoformat() if modified_at else None,
            "changefreq": changefreq.text if changefreq is not None else None,
            "priority": float(priority.text) if priority is not None and priority.text else None,
            "news": news_data if news_data else None
        }

    async def discover_sitemaps(self, base_url: str) -> List[str]:
        """
        Discover sitemaps from robots.txt and common locations.
        """
        sitemaps = []

        parsed = urlparse(base_url)
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"

        try:
            response = await self.client.get(robots_url)
            if response.status_code == 200:
                for line in response.text.splitlines():
                    if line.lower().startswith("sitemap:"):
                        sitemap_url = line.split(":", 1)[1].strip()
                        sitemaps.append(sitemap_url)
                        logger.info(f"Found sitemap in robots.txt: {sitemap_url}")
        except:
            pass

        common_locations = [
            f"{parsed.scheme}://{parsed.netloc}/sitemap.xml",
            f"{parsed.scheme}://{parsed.netloc}/sitemap_index.xml",
            f"{parsed.scheme}://{parsed.netloc}/news-sitemap.xml",
        ]

        for url in common_locations:
            if url not in sitemaps:
                try:
                    response = await self.client.head(url)
                    if response.status_code == 200:
                        sitemaps.append(url)
                        logger.info(f"Found sitemap at common location: {url}")
                except:
                    pass

        return sitemaps