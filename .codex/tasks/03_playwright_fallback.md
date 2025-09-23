# Playwright fallback (respectful)

    For outlets without feeds (or missing items), render with Playwright and extract with readability-lxml.
    - Obey robots.txt; skip when disallowed
    - Exponential backoff; caching of pages
    - Parser strategy per outlet
    
