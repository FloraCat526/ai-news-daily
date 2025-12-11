# 使用说明

## 🚀 快速开始

### 1. 配置邮箱

首先获取 QQ 邮箱授权码：
1. 登录 [QQ 邮箱网页版](https://mail.qq.com)
2. 进入 设置 → 账户
3. 找到 POP3/IMAP/SMTP/Exchange/CardDAV/CalDAV 服务
4. 开启 SMTP 服务
5. 生成授权码并保存

### 2. 启动应用

```bash
# 使用启动脚本（推荐）
chmod +x start.sh
./start.sh

# 或手动启动
source venv/bin/activate
cd backend
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 3. 访问界面

打开浏览器访问：http://localhost:8000

## 📱 功能使用

### 今日资讯页面

1. **立即爬取** - 手动触发爬虫，从10+信息源获取最新资讯
2. **发送邮件** - 立即发送今日TOP6资讯到配置的邮箱
3. **资讯卡片** - 显示评分、来源、标题和原文链接

### 设置页面

1. **邮箱配置**
   - 输入接收日报的邮箱地址

2. **推送时间**
   - 设置每日自动发送时间（默认北京时间 07:00）

3. **信息源选择**
   - google_ai - Google AI Blog
   - deepmind - DeepMind Blog
   - anthropic - Anthropic Blog
   - meta_ai - Meta AI Blog
   - microsoft_ai - Microsoft Research
   - techcrunch - TechCrunch
   - theverge - The Verge
   - hackernews - Hacker News
   - jiqizhixin - 机器之心
   - 36kr - 36氪

4. **关注分类**
   - 图像
   - 视频
   - 多模态
   - 产品发布
   - 技术突破

点击"保存设置"保存配置。

## 🤖 自动化功能

### 定时日报
- 每天北京时间 7:00 自动执行：
  1. 爬取所有信息源
  2. 智能评分和排序
  3. 筛选 TOP6 资讯
  4. 发送精美邮件

### 评分机制
系统综合以下因素评分：
- 公司权重（Google、Anthropic等头部公司更高）
- 关键词匹配（图像、视频、多模态等）
- 时效性（6小时内最高分）
- 内容类型（产品发布、技术突破优先）

## 🛠️ 高级配置

### 环境变量（.env文件）

```env
QQ_EMAIL=your-email@qq.com       # 发件邮箱
QQ_AUTH_CODE=your-auth-code      # QQ邮箱授权码
DATABASE_URL=sqlite:///./news.db # 数据库路径
```

### API接口

系统提供以下API接口：

```bash
# 获取状态
curl http://localhost:8000/api/status

# 手动爬取
curl -X POST http://localhost:8000/api/crawl

# 获取今日TOP资讯
curl http://localhost:8000/api/top-news?limit=6

# 发送邮件
curl -X POST http://localhost:8000/api/send-email

# 获取/保存配置
curl http://localhost:8000/api/config
curl -X POST http://localhost:8000/api/config -H "Content-Type: application/json" -d '{...}'
```

## 📊 数据管理

### 数据存储
- SQLite数据库存储所有资讯
- 自动去重，避免重复资讯
- 保留30天历史数据

### 查看数据库

```bash
# 使用sqlite3查看
sqlite3 backend/news.db
.tables
SELECT * FROM news ORDER BY importance_score DESC LIMIT 10;
.quit
```

## ❓ 常见问题

### 1. 爬虫没有数据
- 检查网络连接
- 部分RSS源可能暂时不可用，系统会自动跳过
- 查看控制台日志了解详情

### 2. 邮件发送失败
- 确认QQ邮箱SMTP服务已开启
- 检查授权码是否正确
- 确认收件邮箱地址无误

### 3. 端口被占用
```bash
# 查看8000端口占用
lsof -i:8000
# 修改启动端口
python3 -m uvicorn app.main:app --port 8001
```

### 4. 定时任务不执行
- 确保应用持续运行
- 检查系统时区设置
- 查看日志确认scheduler状态

## 🔧 开发调试

### 测试组件
```bash
# 测试基础组件
python3 test_simple.py

# 测试爬虫（可能需要较长时间）
python3 test_crawler.py
```

### 查看日志
应用运行时会在控制台输出详细日志，包括：
- 爬虫进度
- 错误信息
- 邮件发送状态
- 定时任务执行情况

## 📝 注意事项

1. **首次运行**会创建数据库和配置文件
2. **爬虫执行**可能需要10-30秒，请耐心等待
3. **邮件内容**为HTML格式，支持大部分邮箱客户端
4. **数据更新**每次爬取会自动去重，不会重复存储

## 🎯 最佳实践

1. **信息源选择**：选择5-8个稳定的源即可
2. **爬取频率**：建议每天1-2次，避免过于频繁
3. **邮箱设置**：使用常用邮箱，确保能及时收到
4. **定期维护**：每月检查一次日志，确保系统正常

祝您使用愉快！有问题请查看 DEPLOY.md 了解部署相关内容。