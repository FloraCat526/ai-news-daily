#!/usr/bin/env python3

import asyncio
import sys
sys.path.append("backend")

from lib.crawler import Crawler
from lib.scorer import NewsScorer
from lib.db import Database

async def test():
    print("🚀 测试爬虫系统...")
    print("=" * 50)

    # 初始化组件
    crawler = Crawler()
    scorer = NewsScorer()
    db = Database()

    # 执行爬虫
    print("\n📡 开始爬取资讯...")
    try:
        all_news = await crawler.crawl_all()
        print(f"✅ 爬取完成，共获取 {len(all_news)} 条资讯")

        # 评分和排序
        for news in all_news:
            news["importance_score"] = scorer.score(news)

        all_news.sort(key=lambda x: x["importance_score"], reverse=True)

        # 显示 TOP 6
        print("\n🏆 TOP 6 资讯：")
        print("-" * 50)
        for i, news in enumerate(all_news[:6], 1):
            print(f"\n{i}. {news.get('title', 'N/A')}")
            print(f"   评分: {news.get('importance_score', 0):.1f}")
            print(f"   来源: {news.get('company', 'N/A')}")
            print(f"   链接: {news.get('source_url', 'N/A')[:50]}...")

        # 保存到数据库
        count = db.add_news(all_news)
        print(f"\n💾 已保存 {count} 条新资讯到数据库")

    except Exception as e:
        print(f"❌ 爬虫错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test())