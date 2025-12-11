from datetime import datetime, timedelta
from lib.sources import COMPANY_WEIGHTS, KEYWORDS


class NewsScorer:
    def __init__(self):
        self.company_weights = COMPANY_WEIGHTS
        self.keywords = KEYWORDS

    def score(self, news: dict) -> float:
        score = 0

        company = news.get("company", "其他")
        score += self.company_weights.get(company, 3)

        title = news.get("title", "")
        keyword_score = self._keyword_score(title)
        score += keyword_score

        if news.get("published_at"):
            try:
                if isinstance(news["published_at"], str):
                    pub_date = datetime.fromisoformat(
                        news["published_at"].replace("Z", "+00:00")
                    )
                else:
                    pub_date = news["published_at"]

                hours_old = (datetime.now(pub_date.tzinfo) - pub_date).total_seconds() / 3600
                if hours_old < 6:
                    score += 5
                elif hours_old < 24:
                    score += 3
                else:
                    score += 1
            except:
                score += 2

        if any(
            kw in title
            for kw in ["图像", "视频", "多模态", "视觉", "图生视频", "视频生成"]
        ):
            score += 5

        return min(score, 50)

    def _keyword_score(self, text: str) -> float:
        score = 0
        text_lower = text.lower()
        for keyword, weight in self.keywords.items():
            if keyword.lower() in text_lower:
                score += weight
        return min(score, 15)

    def deduplicate(self, news_list: list) -> list:
        seen = set()
        unique_news = []

        for item in news_list:
            title = item.get("title", "")
            key = hash(title)
            if key not in seen:
                seen.add(key)
                unique_news.append(item)

        return unique_news
