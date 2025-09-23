import asyncio
from urllib.parse import urlparse, urljoin
from urllib.robotparser import RobotFileParser
import httpx
import logging
from typing import Optional, Dict, Any

logger = logging.getLogger(__name__)


class RobotsChecker:
    def __init__(self, user_agent: str = "CryptoMediaIntel/1.0"):
        self.user_agent = user_agent
        self.robots_cache: Dict[str, RobotFileParser] = {}
        self.client = httpx.AsyncClient(
            timeout=10.0,
            headers={"User-Agent": self.user_agent}
        )

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.client.aclose()

    async def fetch_robots_txt(self, base_url: str) -> Optional[str]:
        """
        Fetch and cache robots.txt for a given domain.
        """
        parsed = urlparse(base_url)
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"

        if robots_url in self.robots_cache:
            return robots_url

        try:
            response = await self.client.get(robots_url)
            if response.status_code == 200:
                robots_content = response.text

                rp = RobotFileParser()
                rp.set_url(robots_url)
                rp.parse(robots_content.splitlines())

                self.robots_cache[robots_url] = rp
                logger.info(f"Fetched robots.txt from {robots_url}")
                return robots_content
            else:
                logger.warning(f"No robots.txt found at {robots_url} (status: {response.status_code})")
                self.robots_cache[robots_url] = None
                return None

        except Exception as e:
            logger.error(f"Error fetching robots.txt from {robots_url}: {e}")
            self.robots_cache[robots_url] = None
            return None

    def can_fetch(self, url: str) -> bool:
        """
        Check if URL can be fetched according to robots.txt.
        """
        parsed = urlparse(url)
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"

        if robots_url not in self.robots_cache:
            logger.warning(f"No robots.txt cached for {robots_url}, assuming allowed")
            return True

        rp = self.robots_cache.get(robots_url)
        if rp is None:
            return True

        can_fetch = rp.can_fetch(self.user_agent, url)
        if not can_fetch:
            logger.warning(f"Robots.txt disallows fetching: {url}")

        return can_fetch

    def get_crawl_delay(self, base_url: str) -> Optional[float]:
        """
        Get crawl delay from robots.txt if specified.
        """
        parsed = urlparse(base_url)
        robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"

        rp = self.robots_cache.get(robots_url)
        if rp and hasattr(rp, 'crawl_delay'):
            delay = rp.crawl_delay(self.user_agent)
            if delay:
                logger.info(f"Crawl delay for {base_url}: {delay}s")
                return delay

        return None

    async def check_and_fetch(self, url: str, base_url: str) -> Dict[str, Any]:
        """
        Check robots.txt and fetch URL if allowed.
        """
        await self.fetch_robots_txt(base_url)

        if not self.can_fetch(url):
            return {
                "allowed": False,
                "reason": "Disallowed by robots.txt",
                "url": url
            }

        crawl_delay = self.get_crawl_delay(base_url)
        if crawl_delay:
            await asyncio.sleep(crawl_delay)

        return {
            "allowed": True,
            "url": url,
            "crawl_delay": crawl_delay
        }