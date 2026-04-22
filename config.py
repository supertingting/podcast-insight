import os
from dotenv import load_dotenv

load_dotenv()

# 阿里云 DashScope
DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY", "")

# Supabase
SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "")

# 播客 RSS 源
PODCAST_RSS_URLS = {
    "硅谷101": "https://feeds.fireside.fm/sv101/rss",
}

# 下载目录
DOWNLOAD_DIR = os.path.join(os.path.dirname(__file__), "downloads")
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# 转写/总结模型
TRANSCRIPTION_MODEL = "paraformer-realtime-v2"  # 阿里云实时语音识别
SUMMARY_MODEL = "qwen-max"  # 通义千问
