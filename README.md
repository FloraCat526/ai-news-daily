# AI 资讯日报邮件助手

一个自动爬取 AI 资讯、智能筛选、定时发送日报邮件的全栈应用。

## 功能特性

- 📰 **多源资讯爬取**：10+ 信息源并发爬取（RSS + API + 网页）
- 🤖 **智能筛选**：基于公司权重、关键词、时效性的综合评分
- 📧 **定时邮件**：每天北京时间 7 点自动发送日报
- 🌐 **Web 平台**：查看资讯、配置爬虫源、手动爬取和发送
- ⚡ **可靠性**：多源冗余、自动重试、错误告警

## 快速开始

### 环境要求
- Python 3.10+
- Node.js 18+

### 后端安装

```bash
cd backend
pip install -r requirements.txt
```

### 前端安装

```bash
cd frontend
npm install
```

### 配置

在 `backend/.env` 中配置：

```env
QQ_EMAIL=your-email@qq.com
QQ_AUTH_CODE=your-auth-code
DATABASE_URL=sqlite:///./news.db
```

### 本地开发

后端：
```bash
cd backend
python app/main.py
```

前端：
```bash
cd frontend
npm run dev
```

访问 `http://localhost:5173`

### Docker 部署

```bash
docker build -t ai-news-daily .
docker run -p 8000:8000 ai-news-daily
```

## 部署到 Railway

1. 推送到 GitHub
2. Railway 连接 GitHub 仓库
3. 配置环境变量：`QQ_EMAIL`, `QQ_AUTH_CODE`
4. 自动部署

## 项目结构

```
ai-news-daily/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── scheduler.py
│   │   ├── api/
│   │   │   ├── news.py
│   │   │   ├── config.py
│   │   │   ├── crawl.py
│   │   │   └── email.py
│   │   └── static/
│   ├── lib/
│   │   ├── db.py
│   │   ├── crawler.py
│   │   ├── sources.py
│   │   ├── scorer.py
│   │   ├── email.py
│   │   └── types.py
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── vite.config.ts
│
└── Dockerfile
```

## License

MIT
