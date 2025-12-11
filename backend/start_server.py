#!/usr/bin/env python3
import os
import uvicorn
from app.main import app
from app.scheduler import start_scheduler

if __name__ == "__main__":
    # 启动定时任务
    start_scheduler(app)

    # 获取端口（Railway 会设置 PORT 环境变量）
    port = int(os.environ.get("PORT", 8000))

    print(f"🚀 Starting server on port {port}")

    # 启动服务器
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port,
        log_level="info"
    )