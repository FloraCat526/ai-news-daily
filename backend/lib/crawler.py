import asyncio
import httpx
import feedparser
from bs4 import BeautifulSoup
from datetime import datetime
from typing import List
from tenacity import retry, stop_after_attempt, wait_exponential
from lib.sources import SOURCES


class NewsSource:
    def __init__(self, name: str, config: dict):
        self.name = name
        self.source_type = config.get("type", "rss")
        self.config = config
        self.company = config.get("company", "其他")

    @retry(
        stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10)
    )
    async def fetch(self) -> List[dict]:
        if self.source_type == "rss":
            return await self._fetch_rss()
        elif self.source_type == "api":
            return await self._fetch_api()
        elif self.source_type == "web":
            return await self._fetch_web()
        return []

    async def _fetch_rss(self) -> List[dict]:
        try:
            feed = feedparser.parse(self.config["url"])
            news = []
            for entry in feed.entries[:5]:
                try:
                    title = entry.get("title", "")
                    link = entry.get("link", "")
                    published = entry.get("published", "")

                    if title and link:
                        news.append(
                            {
                                "title": title,
                                "source_url": link,
                                "published_at": self._parse_date(published),
                                "source": self.name,
                                "company": self.company,
                            }
                        )
                except Exception as e:
                    print(f"Error parsing RSS entry: {e}")

            return news
        except Exception as e:
            print(f"Error fetching RSS from {self.name}: {e}")
            return []

    async def _fetch_api(self) -> List[dict]:
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                resp = await client.get(self.config["endpoint"])
                data = resp.json()

                if self.name == "Hacker News":
                    return self._parse_hackernews(data)
                return []
        except Exception as e:
            print(f"Error fetching API from {self.name}: {e}")
            return []

    async def _fetch_web(self) -> List[dict]:
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                resp = await client.get(self.config["url"])
                soup = BeautifulSoup(resp.text, "html.parser")
                items = soup.select(self.config.get("selector", ""))[:5]
                return [self._parse_item(item) for item in items if item]
        except Exception as e:
            print(f"Error fetching web from {self.name}: {e}")
            return []

    def _parse_hackernews(self, data: dict) -> List[dict]:
        news = []
        for hit in data.get("hits", [])[:5]:
            try:
                title = hit.get("title", "")
                url = hit.get("url", "")

                if title:
                    news.append(
                        {
                            "title": title,
                            "source_url": url or f"https://news.ycombinator.com/item?id={hit.get('objectID')}",
                            "published_at": datetime.now(),
                            "source": self.name,
                            "company": "Hacker News",
                        }
                    )
            except Exception as e:
                print(f"Error parsing HN item: {e}")

        return news

    def _parse_item(self, item) -> dict:
        return {
            "title": item.get_text(),
            "source_url": item.get("href", ""),
            "published_at": datetime.now(),
            "source": self.name,
            "company": self.company,
        }

    def _parse_date(self, date_str: str):
        if not date_str:
            return datetime.now()

        date_formats = [
            "%a, %d %b %Y %H:%M:%S %z",
            "%Y-%m-%dT%H:%M:%S%z",
            "%Y-%m-%dT%H:%M:%SZ",
            "%Y-%m-%d %H:%M:%S",
        ]

        for fmt in date_formats:
            try:
                return datetime.strptime(date_str.replace("UTC", "+0000"), fmt)
            except:
                continue

        return datetime.now()


class Crawler:
    def __init__(self):
        self.sources = [
            NewsSource(name, config) for name, config in SOURCES.items()
        ]

    async def crawl_all(self) -> List[dict]:
        tasks = [source.fetch() for source in self.sources]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        all_news = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                print(f"Crawler error for {self.sources[i].name}: {result}")
            elif result:
                all_news.extend(result)

        return self._deduplicate(all_news)

    def _deduplicate(self, news: List[dict]) -> List[dict]:
        seen = set()
        unique_news = []

        for item in news:
            key = hash(item["title"])
            if key not in seen:
                seen.add(key)
                unique_news.append(item)

        return unique_news
