from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime
import pytz
import asyncio
from lib.db import Database
from lib.crawler import Crawler
from lib.scorer import NewsScorer
from lib.email import EmailService


def start_scheduler(app):
    db = Database()
    crawler = Crawler()
    scorer = NewsScorer()
    email_service = EmailService()

    scheduler = BackgroundScheduler()

    async def daily_task():
        try:
            print("[Scheduler] Starting daily crawl and email...")

            all_news = await crawler.crawl_all()
            all_news = scorer.deduplicate(all_news)

            for news in all_news:
                news["importance_score"] = scorer.score(news)

            all_news.sort(key=lambda x: x["importance_score"], reverse=True)

            count = db.add_news(all_news)
            print(f"[Scheduler] Crawled {count} new items")

            config = db.get_config()
            if config and config.get("email"):
                news = db.get_top_news(6)
                success = await email_service.send_daily_report(
                    config["email"], news
                )

                if success:
                    today = datetime.now().strftime("%Y-%m-%d")
                    news_ids = [item["id"] for item in news]
                    db.save_daily_report(today, news_ids, "sent")
                    print("[Scheduler] Email sent successfully")
                else:
                    print("[Scheduler] Failed to send email")
            else:
                print("[Scheduler] No email configured")

        except Exception as e:
            print(f"[Scheduler] Error: {e}")

    def sync_wrapper():
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(daily_task())

    tz = pytz.timezone("Asia/Shanghai")
    scheduler.add_job(
        sync_wrapper,
        CronTrigger(hour=7, minute=0, timezone=tz),
        id="daily_news",
        name="Daily News Crawl and Email",
    )

    scheduler.start()
    print("✅ Scheduler started (Daily at 07:00 Shanghai time)")
