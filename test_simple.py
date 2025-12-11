#!/usr/bin/env python3

import sys
sys.path.append("backend")

from lib.db import Database
from lib.scorer import NewsScorer
from datetime import datetime

def test():
    print("🚀 测试系统组件...")

    # 测试数据库
    db = Database()
    print("✅ 数据库初始化成功")

    # 测试评分系统
    scorer = NewsScorer()
    test_news = {
        "title": "Google发布新的多模态AI模型",
        "company": "Google",
        "published_at": datetime.now()
    }
    score = scorer.score(test_news)
    print(f"✅ 评分系统测试: {score:.1f} 分")

    # 测试数据插入
    test_data = [{
        "title": f"测试新闻 {i}",
        "source_url": f"http://example.com/{i}",
        "company": "测试公司",
        "importance_score": i * 10
    } for i in range(1, 4)]

    count = db.add_news(test_data)
    print(f"✅ 数据库插入测试: 插入了 {count} 条数据")

    # 读取数据
    today = datetime.now().strftime("%Y-%m-%d")
    news = db.get_news_by_date(today)
    print(f"✅ 数据库读取测试: 读取了 {len(news)} 条数据")

    print("\n🎉 所有测试通过！")

if __name__ == "__main__":
    test()