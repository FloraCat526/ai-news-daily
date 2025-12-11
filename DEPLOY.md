# 部署指南

## 本地运行

### 快速启动
```bash
chmod +x start.sh
./start.sh
```

首次运行会要求输入：
- QQ 邮箱
- QQ 邮箱授权码（在 QQ 邮箱设置 > 账户 > POP3/SMTP 服务中获取）

### 手动运行
```bash
# 1. 创建 .env 文件
cp backend/.env.example .env
# 编辑 .env 填入你的邮箱信息

# 2. 安装依赖
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt

cd frontend
npm install
npm run build
cd ..

# 3. 启动服务
cd backend
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

访问 http://localhost:8000

## 部署到 Railway

### 方式 1：使用 Railway CLI

1. 安装 Railway CLI:
```bash
npm i -g @railway/cli
```

2. 登录:
```bash
railway login
```

3. 创建新项目:
```bash
railway init
```

4. 设置环境变量:
```bash
railway variables set QQ_EMAIL=your-email@qq.com
railway variables set QQ_AUTH_CODE=your-auth-code
```

5. 部署:
```bash
railway up
```

### 方式 2：通过 GitHub

1. **推送到 GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/your-username/ai-news-daily.git
git push -u origin main
```

2. **在 Railway Dashboard**
- 访问 https://railway.app
- 点击 "New Project"
- 选择 "Deploy from GitHub repo"
- 选择你的仓库
- 自动部署

3. **配置环境变量**
在 Railway Dashboard > Variables 中添加：
- `QQ_EMAIL`: 你的 QQ 邮箱
- `QQ_AUTH_CODE`: QQ 邮箱授权码

4. **获取部署地址**
部署成功后，在 Settings > Domains 中生成公开 URL

## 部署到 Vercel（备选）

由于爬虫需要长时间运行，Vercel 不太适合，但可以这样部署：

1. **修改为 Serverless 架构**
- 爬虫改为外部定时触发
- 使用 GitHub Actions 定时调用

2. **部署命令**
```bash
vercel
```

## Docker 部署

### 本地 Docker
```bash
docker build -t ai-news-daily .
docker run -p 8000:8000 \
  -e QQ_EMAIL=your-email@qq.com \
  -e QQ_AUTH_CODE=your-auth-code \
  ai-news-daily
```

### Docker Compose
```bash
docker-compose up
```

## 配置定时任务（如果部署环境不支持内置定时）

### 使用 GitHub Actions

创建 `.github/workflows/daily-crawl.yml`:

```yaml
name: Daily News Crawl

on:
  schedule:
    - cron: '0 23 * * *'  # UTC 时间 23:00 = 北京时间 07:00
  workflow_dispatch:  # 允许手动触发

jobs:
  crawl:
    runs-on: ubuntu-latest
    steps:
      - name: Trigger crawl and send email
        run: |
          curl -X POST https://your-app.railway.app/api/crawl
          curl -X POST https://your-app.railway.app/api/send-email
```

### 使用 Cron Job (Linux 服务器)

```bash
crontab -e
```

添加：
```
0 7 * * * curl -X POST http://localhost:8000/api/crawl && curl -X POST http://localhost:8000/api/send-email
```

## 常见问题

### 1. QQ 邮箱授权码获取
1. 登录 QQ 邮箱网页版
2. 设置 > 账户
3. POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV 服务
4. 开启 SMTP 服务
5. 生成授权码

### 2. 爬虫失败
- 检查网络连接
- 查看日志：部分 RSS 源可能暂时不可用，不影响整体功能

### 3. 邮件发送失败
- 确认授权码正确
- 确认 SMTP 服务已开启
- 检查收件邮箱是否正确

### 4. Railway 免费额度
- Railway 免费层提供 $5/月额度
- 对于个人项目完全够用
- 可以设置支出警报

## 监控和维护

### 查看日志
```bash
# Railway
railway logs

# Docker
docker logs container-id

# 本地
查看控制台输出
```

### 数据库维护
数据库会自动清理 30 天前的旧数据，无需手动维护。

### 更新部署
```bash
git pull
railway up
# 或重新构建 Docker
docker-compose up --build
```

## 技术支持

如有问题，请：
1. 查看控制台日志
2. 确认环境变量配置正确
3. 检查网络连接

祝使用愉快！🚀