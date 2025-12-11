from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel


class News(BaseModel):
    id: Optional[int] = None
    title: str
    summary: Optional[str] = None
    source_url: str
    company: str
    category: str
    importance_score: float
    published_at: datetime
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class Config(BaseModel):
    id: Optional[int] = None
    sources: List[str]
    push_time: str
    email: str
    categories: List[str]
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class DailyReport(BaseModel):
    id: Optional[int] = None
    date: str
    news_ids: str
    sent_at: Optional[datetime] = None
    status: str

    class Config:
        from_attributes = True
