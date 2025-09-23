# Feeds & sitemap ingestion

    Implement feed ingestion with feedparser + httpx:
    - Conditional requests (ETag, If-Modified-Since)
    - robots.txt check; rate limiting (1-2 r/s per domain)
    - Normalize to Article model; dedupe by URL
    - Integration tests with fixtures
    
