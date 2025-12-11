import sqlite3
import os
from datetime import datetime
from typing import List, Optional
import json

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./news.db")
DB_PATH = DATABASE_URL.replace("sqlite:///", "")


class Database:
    def __init__(self):
        self.db_path = DB_PATH
        self.init_db()

    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_db(self):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS news (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT UNIQUE NOT NULL,
                summary TEXT,
                source_url TEXT,
                company TEXT,
                category TEXT,
                importance_score REAL,
                published_at TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS config (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sources TEXT,
                push_time TEXT DEFAULT '07:00',
                email TEXT,
                categories TEXT,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS daily_reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT UNIQUE,
                news_ids TEXT,
                sent_at TIMESTAMP,
                status TEXT DEFAULT 'pending'
            )
        """
        )

        conn.commit()
        conn.close()

    def add_news(self, news_list: List[dict]) -> int:
        conn = self.get_connection()
        cursor = conn.cursor()
        count = 0

        for news in news_list:
            try:
                cursor.execute(
                    """
                    INSERT INTO news (title, summary, source_url, company, category, importance_score, published_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                    (
                        news["title"],
                        news.get("summary"),
                        news.get("source_url"),
                        news.get("company"),
                        news.get("category", "资讯"),
                        news.get("importance_score", 0),
                        news.get("published_at", datetime.now()),
                    ),
                )
                count += 1
            except sqlite3.IntegrityError:
                pass

        conn.commit()
        conn.close()
        return count

    def get_news_by_date(self, date: str) -> List[dict]:
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM news WHERE DATE(created_at) = ? ORDER BY importance_score DESC LIMIT 20
        """,
            (date,),
        )

        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def get_top_news(self, limit: int = 6) -> List[dict]:
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM news WHERE DATE(created_at) = DATE('now') ORDER BY importance_score DESC LIMIT ?
        """,
            (limit,),
        )

        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def save_config(
        self, sources: List[str], push_time: str, email: str, categories: List[str]
    ):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("DELETE FROM config")

        cursor.execute(
            """
            INSERT INTO config (sources, push_time, email, categories)
            VALUES (?, ?, ?, ?)
        """,
            (
                json.dumps(sources),
                push_time,
                email,
                json.dumps(categories),
            ),
        )

        conn.commit()
        conn.close()

    def get_config(self) -> Optional[dict]:
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM config LIMIT 1")
        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                "id": row["id"],
                "sources": json.loads(row["sources"]),
                "push_time": row["push_time"],
                "email": row["email"],
                "categories": json.loads(row["categories"]),
            }
        return None

    def save_daily_report(self, date: str, news_ids: List[int], status: str = "sent"):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT OR REPLACE INTO daily_reports (date, news_ids, sent_at, status)
            VALUES (?, ?, ?, ?)
        """,
            (date, json.dumps(news_ids), datetime.now(), status),
        )

        conn.commit()
        conn.close()

    def get_daily_report(self, date: str) -> Optional[dict]:
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM daily_reports WHERE date = ?", (date,))
        row = cursor.fetchone()
        conn.close()

        if row:
            return {
                "id": row["id"],
                "date": row["date"],
                "news_ids": json.loads(row["news_ids"]),
                "sent_at": row["sent_at"],
                "status": row["status"],
            }
        return None

    def clear_old_news(self, days: int = 30):
        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            DELETE FROM news WHERE DATE(created_at) < DATE('now', '-' || ? || ' days')
        """,
            (days,),
        )

        conn.commit()
        conn.close()
