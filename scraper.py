import asyncio
import aiohttp
from bs4 import BeautifulSoup

async def fetch_page(session, url):
  async with session.get(url) as response:
    return await response.text()

async def scrape_url(session, url):
  html = await fetch_page(session, url)
  soup = BeautifulSoup(html, 'html.parser')

  title = soup.find('title')
  title_text = title.string if title else 'no title'
  return {'url': url, 'title': title_text}

async def scrape_multiple(urls):
  async with aiohttp.ClientSession() as session:
    tasks = [scrape_url(session, url)for url in urls]
    results = await asyncio.gather(*tasks)
    return results

urls = ["https://www.youtube.com/watch?v=Qb9s3UiMSTA",
    "https://python.org",
    "https://luma.com/IterateHacks",
    "https://stackoverflow.com",
    "https://reddit.com"]

results = await (scrape_multiple(urls))

print(results)
