"""音频下载模块"""
import os
import requests
from pathlib import Path
import config


def download_audio(url: str, filename: str = None) -> str:
    """下载音频文件"""
    if not filename:
        # 从 URL 提取文件名
        filename = url.split("/")[-1]
        if not filename.endswith(".mp3"):
            filename += ".mp3"
    
    filepath = os.path.join(config.DOWNLOAD_DIR, filename)
    
    # 如果文件已存在，跳过下载
    if os.path.exists(filepath):
        print(f"文件已存在: {filepath}")
        return filepath
    
    print(f"下载音频: {url}")
    print(f"保存到: {filepath}")
    
    response = requests.get(url, stream=True)
    response.raise_for_status()
    
    total_size = int(response.headers.get('content-length', 0))
    downloaded = 0
    
    with open(filepath, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
                downloaded += len(chunk)
                if total_size > 0:
                    progress = (downloaded / total_size) * 100
                    print(f"\r下载进度: {progress:.1f}%", end="")
    
    print(f"\n下载完成! 文件大小: {os.path.getsize(filepath) / 1024 / 1024:.1f} MB")
    return filepath


if __name__ == "__main__":
    # 测试
    test_url = "https://aphid.fireside.fm/d/1437767933/f0f20376-8faf-4940-b920-84af6c734e2d/b2be7093-3366-4ee2-8a7a-625f06206ae5.mp3"
    filepath = download_audio(test_url, "test_episode.mp3")
    print(f"文件路径: {filepath}")
