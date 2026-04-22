# Podcast Insight

AI 播客内容分析与自媒体文章生成工具

## 功能

- 📡 RSS 订阅播客节目
- 🎵 下载音频文件
- 📝 Whisper 语音转文字（阿里云 DashScope）
- 🤖 AI 内容总结与洞察提取（通义千问）
- 📰 生成微信公众号风格文章

## 支持的播客

- 硅谷101 (RSS: `https://feeds.fireside.fm/sv101/rss`)

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env，填入你的 API Keys
```

### 3. 运行

```bash
python main.py
```

## 环境变量

| 变量 | 说明 |
|------|------|
| `DASHSCOPE_API_KEY` | 阿里云 DashScope API Key |
| `SUPABASE_URL` | Supabase 项目 URL |
| `SUPABASE_KEY` | Supabase API Key |

## 项目结构

```
podcast-insight/
├── main.py              # 主程序入口
├── rss_fetcher.py      # RSS 订阅与解析
├── audio_downloader.py # 音频下载
├── transcriber.py      # Whisper 转写
├── summarizer.py       # AI 总结
├── article_generator.py # 文章生成
├── config.py           # 配置管理
├── requirements.txt    # Python 依赖
└── .env.example        # 环境变量示例
```

## 输出示例

运行后会生成类似以下的公众号文章：

```
# 未来实拍电影还存在吗？AI给影视人的恐惧与自由

## 核心洞察

### 1. AI 正在颠覆电影制作流程
- 证据：Sora、Runway 等工具的出现...
- 分析：传统拍摄周期从数月缩短到...

### 2. 演员面临前所未有的挑战
- 证据：数字人技术日趋成熟...
- 分析：...
```

## License

MIT
