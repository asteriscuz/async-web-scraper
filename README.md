# async-web-scraper
Async web scraper built with Python - Day 2 of AI Engineer roadmap

# Async Web Scraper

A simple asynchronous web scraper built with Python to demonstrate concurrent HTTP requests.

## What it does
Scrapes multiple websites concurrently using `asyncio` and `aiohttp`, extracting page titles in parallel.

## Why async?
- **Sequential scraping**: 5 websites × 2 seconds = 10 seconds
- **Async scraping**: All 5 at once = ~2 seconds

## Installation
```bash
pip install aiohttp beautifulsoup4
```

## Usage
```bash
python scraper.py
```

## Tech Stack
- Python asyncio
- aiohttp (async HTTP client)
- BeautifulSoup4 (HTML parsing)

## Learning Goal
Day 2 of my AI Engineer roadmap - learning async programming for handling concurrent LLM API calls in production systems.
