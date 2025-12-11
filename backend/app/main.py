from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os
from datetime import datetime
import asyncio

from lib.db import Database
from lib.crawler import Crawler
from lib.scorer import NewsScorer
from lib.email import EmailService

app = FastAPI(title="AI News Daily")

db = Database()
crawler = Crawler()
scorer = NewsScorer()
email_service = EmailService()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/api/crawl")
async def manual_crawl():
    try:
        all_news = await crawler.crawl_all()
        all_news = scorer.deduplicate(all_news)

        for news in all_news:
            news["importance_score"] = scorer.score(news)

        all_news.sort(key=lambda x: x["importance_score"], reverse=True)

        count = db.add_news(all_news)

        return {
            "success": True,
            "count": count,
            "total_crawled": len(all_news),
            "timestamp": datetime.now().isoformat(),
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/api/news")
def get_today_news():
    try:
        today = datetime.now().strftime("%Y-%m-%d")
        news = db.get_news_by_date(today)

        for item in news:
            if "created_at" in item:
                del item["created_at"]

        return {"success": True, "data": news, "count": len(news)}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/api/top-news")
def get_top_news(limit: int = 6):
    try:
        news = db.get_top_news(limit)

        for item in news:
            if "created_at" in item:
                del item["created_at"]

        return {"success": True, "data": news, "count": len(news)}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.post("/api/send-email")
async def send_email_report():
    try:
        config = db.get_config()
        if not config or not config.get("email"):
            raise HTTPException(
                status_code=400, detail="Email not configured"
            )

        news = db.get_top_news(6)
        if not news:
            raise HTTPException(
                status_code=400, detail="No news available"
            )

        success = await email_service.send_daily_report(
            config["email"], news
        )

        if success:
            today = datetime.now().strftime("%Y-%m-%d")
            news_ids = [item["id"] for item in news]
            db.save_daily_report(today, news_ids, "sent")

        return {
            "success": success,
            "message": "Email sent" if success else "Failed to send email",
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/api/config")
def get_config():
    try:
        config = db.get_config()
        if not config:
            return {
                "success": True,
                "data": {
                    "sources": list(
                        [
                            "google_ai",
                            "deepmind",
                            "anthropic",
                            "meta_ai",
                            "microsoft_ai",
                            "techcrunch",
                            "theverge",
                            "hackernews",
                            "jiqizhixin",
                            "36kr",
                        ]
                    ),
                    "push_time": "07:00",
                    "email": "",
                    "categories": ["图像", "视频", "多模态"],
                },
            }

        return {"success": True, "data": config}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.post("/api/config")
def save_config(config: dict):
    try:
        db.save_config(
            config.get("sources", []),
            config.get("push_time", "07:00"),
            config.get("email", ""),
            config.get("categories", []),
        )

        return {"success": True, "message": "Config saved"}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/api/history")
def get_history(date: str = None):
    try:
        if not date:
            date = datetime.now().strftime("%Y-%m-%d")

        report = db.get_daily_report(date)
        news_list = []

        if report:
            for news_id in report.get("news_ids", []):
                news_list.append({"id": news_id})

        return {"success": True, "data": report, "news": news_list}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/api/status")
def get_status():
    return {
        "status": "running",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat(),
    }


@app.get("/")
async def root():
    return FileResponse("app/static/index.html")


@app.get("/{path:path}")
async def serve_static(path: str):
    file_path = os.path.join("app/static", path)
    if os.path.isfile(file_path):
        return FileResponse(file_path)
    return FileResponse("app/static/index.html")


if __name__ == "__main__":
    import uvicorn
    from app.scheduler import start_scheduler

    start_scheduler(app)

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
    )
