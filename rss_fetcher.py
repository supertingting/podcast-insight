"""RSS 播客订阅解析"""
import feedparser
from typing import List, Dict, Optional
from datetime import datetime
import config


def fetch_latest_episodes(podcast_name: str, limit: int = 5) -> List[Dict]:
    """获取播客最新几期节目"""
    rss_url = config.PODCAST_RSS_URLS.get(podcast_name)
    if not rss_url:
        raise ValueError(f"Unknown podcast: {podcast_name}")

    feed = feedparser.parse(rss_url)
    
    episodes = []
    for entry in feed.entries[:limit]:
        # 提取音频链接
        enclosure = entry.get("enclosure", {})
        audio_url = enclosure.get("url", "")
        
        # 提取时长
        duration = entry.get("itunes_duration", "")
        
        # 提取发布日期
        pub_date = entry.get("published", "")
        
        # 提取描述（清理 HTML）
        description = entry.get("description", "")
        if description:
            # 简单清理 HTML 标签
            import re
            description = re.sub(r'<[^>]+>', '', description)
            description = description.strip()[:500]  # 截取前500字符
        
        episode = {
            "title": entry.get("title", ""),
            "link": entry.get("link", ""),
            "audio_url": audio_url,
            "duration": duration,
            "pub_date": pub_date,
            "description": description,
            "guid": entry.get("id", ""),
        }
        episodes.append(episode)
    
    return episodes


def get_latest_episode(podcast_name: str) -> Dict:
    """获取最新一期节目"""
    episodes = fetch_latest_episodes(podcast_name, limit=1)
    if not episodes:
        raise ValueError(f"No episodes found for {podcast_name}")
    return episodes[0]


if __name__ == "__main__":
    # 测试
    episode = get_latest_episode("硅谷101")
    print(f"最新一期: {episode['title']}")
    print(f"日期: {episode['pub_date']}")
    print(f"音频: {episode['audio_url']}")
