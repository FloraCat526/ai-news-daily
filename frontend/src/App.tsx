import { useState, useEffect } from 'react'
import axios from 'axios'
import './App.css'

interface News {
  id: number
  title: string
  summary?: string
  source_url: string
  company: string
  importance_score: number
}

interface Config {
  sources: string[]
  push_time: string
  email: string
  categories: string[]
}

const API_BASE = ''

function App() {
  const [news, setNews] = useState<News[]>([])
  const [config, setConfig] = useState<Config | null>(null)
  const [loading, setLoading] = useState(false)
  const [activeTab, setActiveTab] = useState<'news' | 'config'>('news')
  const [message, setMessage] = useState('')

  const allSources = [
    'google_ai',
    'deepmind',
    'anthropic',
    'meta_ai',
    'microsoft_ai',
    'techcrunch',
    'theverge',
    'hackernews',
    'jiqizhixin',
    '36kr',
  ]

  const allCategories = ['图像', '视频', '多模态', '产品发布', '技术突破']

  useEffect(() => {
    loadNews()
    loadConfig()
  }, [])

  const loadNews = async () => {
    try {
      const res = await axios.get(`${API_BASE}/api/top-news?limit=6`)
      if (res.data.success) {
        setNews(res.data.data)
      }
    } catch (error) {
      console.error('Failed to load news:', error)
    }
  }

  const loadConfig = async () => {
    try {
      const res = await axios.get(`${API_BASE}/api/config`)
      if (res.data.success) {
        setConfig(res.data.data)
      }
    } catch (error) {
      console.error('Failed to load config:', error)
    }
  }

  const handleCrawl = async () => {
    setLoading(true)
    setMessage('正在爬取资讯...')
    try {
      const res = await axios.post(`${API_BASE}/api/crawl`)
      if (res.data.success) {
        setMessage(`✅ 成功爬取 ${res.data.count} 条新资讯`)
        await loadNews()
      } else {
        setMessage(`❌ 爬取失败: ${res.data.error}`)
      }
    } catch (error) {
      setMessage(`❌ 错误: ${error}`)
    } finally {
      setLoading(false)
      setTimeout(() => setMessage(''), 3000)
    }
  }

  const handleSendEmail = async () => {
    setLoading(true)
    setMessage('正在发送邮件...')
    try {
      const res = await axios.post(`${API_BASE}/api/send-email`)
      if (res.data.success) {
        setMessage('✅ 邮件发送成功')
      } else {
        setMessage(`❌ 发送失败: ${res.data.error}`)
      }
    } catch (error) {
      setMessage(`❌ 错误: ${error}`)
    } finally {
      setLoading(false)
      setTimeout(() => setMessage(''), 3000)
    }
  }

  const handleSaveConfig = async () => {
    if (!config) return

    setLoading(true)
    setMessage('正在保存设置...')
    try {
      const res = await axios.post(`${API_BASE}/api/config`, config)
      if (res.data.success) {
        setMessage('✅ 设置保存成功')
      } else {
        setMessage(`❌ 保存失败: ${res.data.error}`)
      }
    } catch (error) {
      setMessage(`❌ 错误: ${error}`)
    } finally {
      setLoading(false)
      setTimeout(() => setMessage(''), 3000)
    }
  }

  const toggleSource = (source: string) => {
    if (!config) return
    const newSources = config.sources.includes(source)
      ? config.sources.filter((s) => s !== source)
      : [...config.sources, source]
    setConfig({ ...config, sources: newSources })
  }

  const toggleCategory = (category: string) => {
    if (!config) return
    const newCategories = config.categories.includes(category)
      ? config.categories.filter((c) => c !== category)
      : [...config.categories, category]
    setConfig({ ...config, categories: newCategories })
  }

  return (
    <div className="app">
      <header className="header">
        <div className="header-content">
          <h1>🤖 AI 资讯日报助手</h1>
          <p>每天精选 6 条最新 AI 资讯</p>
        </div>
      </header>

      <div className="container">
        <div className="tabs">
          <button
            className={`tab ${activeTab === 'news' ? 'active' : ''}`}
            onClick={() => setActiveTab('news')}
          >
            📰 今日资讯
          </button>
          <button
            className={`tab ${activeTab === 'config' ? 'active' : ''}`}
            onClick={() => setActiveTab('config')}
          >
            ⚙️ 设置
          </button>
        </div>

        {message && <div className="message">{message}</div>}

        {activeTab === 'news' && (
          <div className="news-section">
            <div className="actions">
              <button
                onClick={handleCrawl}
                disabled={loading}
                className="btn btn-primary"
              >
                {loading ? '加载中...' : '🔄 立即爬取'}
              </button>
              <button
                onClick={handleSendEmail}
                disabled={loading}
                className="btn btn-success"
              >
                {loading ? '加载中...' : '📧 发送邮件'}
              </button>
            </div>

            <div className="news-grid">
              {news.length === 0 ? (
                <div className="empty">
                  <p>暂无资讯，点击"立即爬取"获取最新信息</p>
                </div>
              ) : (
                news.map((item, index) => (
                  <div key={item.id} className="news-card">
                    <div className="news-header">
                      <span className="rank">#{index + 1}</span>
                      <span className="score">评分: {item.importance_score.toFixed(1)}</span>
                    </div>
                    <h3 className="news-title">{item.title}</h3>
                    <p className="news-company">来源: {item.company}</p>
                    {item.summary && (
                      <p className="news-summary">{item.summary}</p>
                    )}
                    <a
                      href={item.source_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="news-link"
                    >
                      → 查看原文
                    </a>
                  </div>
                ))
              )}
            </div>
          </div>
        )}

        {activeTab === 'config' && config && (
          <div className="config-section">
            <div className="config-group">
              <label>📧 邮箱</label>
              <input
                type="email"
                value={config.email}
                onChange={(e) => setConfig({ ...config, email: e.target.value })}
                placeholder="623996689@qq.com"
              />
            </div>

            <div className="config-group">
              <label>🕐 推送时间</label>
              <input
                type="time"
                value={config.push_time}
                onChange={(e) => setConfig({ ...config, push_time: e.target.value })}
              />
              <small>北京时间</small>
            </div>

            <div className="config-group">
              <label>📡 信息源</label>
              <div className="checkbox-group">
                {allSources.map((source) => (
                  <label key={source} className="checkbox-label">
                    <input
                      type="checkbox"
                      checked={config.sources.includes(source)}
                      onChange={() => toggleSource(source)}
                    />
                    {source}
                  </label>
                ))}
              </div>
            </div>

            <div className="config-group">
              <label>📌 关注分类</label>
              <div className="checkbox-group">
                {allCategories.map((category) => (
                  <label key={category} className="checkbox-label">
                    <input
                      type="checkbox"
                      checked={config.categories.includes(category)}
                      onChange={() => toggleCategory(category)}
                    />
                    {category}
                  </label>
                ))}
              </div>
            </div>

            <button
              onClick={handleSaveConfig}
              disabled={loading}
              className="btn btn-primary"
            >
              {loading ? '保存中...' : '💾 保存设置'}
            </button>
          </div>
        )}
      </div>
    </div>
  )
}

export default App
