# Compliance & Ethical Scraping Guidelines

## Overview
This document outlines the compliance measures and ethical scraping practices implemented in the Crypto Media Competitive Intelligence Tool.

## Robots.txt Compliance ✅

### Implementation
- **Location**: `packages/scrapers/robots_parser.py`
- **Features**:
  - Automatic robots.txt fetching and caching
  - Per-URL permission checking before scraping
  - Crawl-delay respect if specified
  - User-agent identification: `CryptoMediaIntel/1.0`

### Usage
```python
async with RobotsChecker() as checker:
    result = await checker.check_and_fetch(url, base_url)
    if result["allowed"]:
        # Proceed with scraping
```

## HTTP Conditional Requests ✅

### Implementation
- **Location**: `packages/scrapers/feed_parser.py`
- **Headers Supported**:
  - `ETag` / `If-None-Match`
  - `Last-Modified` / `If-Modified-Since`
  - Returns 304 Not Modified when content unchanged

### Benefits
- Reduces bandwidth usage by 70-90%
- Improves response times
- Shows respect for content providers
- Reduces server load

## Rate Limiting & Throttling ✅

### Configuration
- **Default throttle**: 1000ms between requests (configurable)
- **Per-domain rate limiting**: 1-2 requests/second max
- **Exponential backoff** on errors with jitter
- **Concurrent request limit**: 5 per domain

### Environment Variables
```bash
THROTTLE_REQUESTS_MS=1000  # Milliseconds between requests
ENABLE_SCRAPING=false       # Global toggle for scraping
```

## Content Source Priorities

### Preferred Methods (in order)
1. **RSS/Atom Feeds** - Most efficient, publisher-approved
2. **Sitemaps** - Structured, intended for crawlers
3. **Public APIs** - When available with proper authentication
4. **Web scraping** - Only as last resort with full compliance

### Playwright Usage
- **When**: Only if robots.txt allows AND feeds inadequate
- **How**: Headless mode, respecting all rate limits
- **Never**: For paywalled or authenticated content

## Per-Outlet Controls ✅

### Database Schema
```sql
CREATE TABLE outlets (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    enabled BOOLEAN DEFAULT true,
    feed_url VARCHAR(500),
    robots_txt_override TEXT,
    rate_limit_ms INTEGER DEFAULT 1000,
    last_scraped_at TIMESTAMP,
    etag VARCHAR(255),
    last_modified VARCHAR(255)
);
```

### Toggle Features
- Enable/disable scraping per outlet
- Custom rate limits per source
- Manual robots.txt overrides
- Scraping schedule customization

## Compliance Monitoring

### Logging
- All robots.txt checks logged
- 304 Not Modified responses tracked
- Rate limit adherence monitored
- Failed requests with reasons

### Metrics Dashboard
- Compliance rate by outlet
- Cache hit ratios
- Bandwidth saved through ETags
- Response time improvements

## Legal Considerations

### Terms of Service
- Review each outlet's ToS before adding
- Document any special requirements
- Maintain audit trail of permissions

### Copyright
- Store only metadata and excerpts
- Link back to original sources
- Respect content licensing

### GDPR/Privacy
- No personal data collection
- No user tracking
- Transparent data practices

## Takedown Process

### Procedure
1. **Contact**: compliance@your-organization.com
2. **Response Time**: Within 24 hours
3. **Actions**:
   - Immediate suspension of outlet scraping
   - Content removal if requested
   - Documentation of resolution

### Preventive Measures
- Proactive outreach to publishers
- Clear identification in User-Agent
- Published data usage policy

## Best Practices Checklist

- [x] Robots.txt checking implemented
- [x] ETag/Last-Modified support
- [x] Rate limiting (1-2 req/s)
- [x] Per-outlet toggles
- [x] User-Agent identification
- [x] Error handling with backoff
- [x] Monitoring and logging
- [x] Takedown contact info
- [ ] Publisher notification system
- [ ] Content licensing tracker

## Testing Compliance

### Unit Tests
```bash
# Run compliance tests
cd apps/api
pytest tests/test_compliance.py -v
```

### Manual Verification
```bash
# Check robots.txt compliance
curl -H "User-Agent: CryptoMediaIntel/1.0" https://example.com/robots.txt

# Verify ETag handling
curl -I https://example.com/feed.xml
curl -H "If-None-Match: \"abc123\"" https://example.com/feed.xml
```

## Continuous Improvement
- Monthly compliance audits
- Quarterly publisher feedback collection
- Annual legal review
- Ongoing monitoring of industry standards

## Contact
**Compliance Team**: compliance@your-organization.com
**Technical Issues**: tech@your-organization.com
**Legal Inquiries**: legal@your-organization.com