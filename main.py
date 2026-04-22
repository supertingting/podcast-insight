"""
Podcast Insight - AI 播客内容分析与自媒体文章生成
主程序入口
"""
import os
import sys
import json
from datetime import datetime

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import config
from rss_fetcher import get_latest_episode, fetch_latest_episodes
from audio_downloader import download_audio
from transcriber import transcribe_audio
from summarizer import summarize_text, extract_insights
from article_generator import generate_brief_article


def main():
    """主流程：获取最新一期 -> 下载 -> 转写 -> 生成文章"""
    
    print("=" * 50)
    print("🎙️  Podcast Insight - 硅谷101 文章生成")
    print("=" * 50)
    
    # 1. 获取最新一期节目
    print("\n📡 步骤1: 获取最新节目...")
    episode = get_latest_episode("硅谷101")
    print(f"   标题: {episode['title']}")
    print(f"   日期: {episode['pub_date']}")
    print(f"   时长: {episode['duration']}")
    
    # 2. 下载音频
    print("\n🎵 步骤2: 下载音频...")
    audio_file = download_audio(episode['audio_url'], f"sv101_{episode['guid'][:8]}.mp3")
    print(f"   文件: {audio_file}")
    
    # 3. 转写（这里先用模拟数据演示，因为音频文件较大）
    print("\n📝 步骤3: 语音转文字...")
    print("   ⚠️  实际转写需要较长时间，这里用示例演示...")
    
    # 模拟转写结果（实际使用时请取消注释）
    # transcript = transcribe_audio(audio_file)
    
    # 由于音频较大，我们先用一期文字稿来演示
    # 这里是模拟的文字稿内容（E234期：AI电影相关）
    sample_transcript = """
    嘉宾：资深电影制作人、AI领域研究者
    
    核心内容：
    1. AI生成视频技术的发展现状
    - Sora、Runway、Pika等工具的对比
    - 生成视频的质量已经接近实拍
    - 但在情感表达、演员表演方面仍有差距
    
    2. 电影制作人的态度
    - 一派认为AI是工具，不会取代创作
    - 另一派担忧AI会冲击整个行业
    - 大多数人处于观望状态
    
    3. 实际影响
    - 预告片、海报已经大量使用AI
    - 独立电影制作成本大幅降低
    - 好莱坞大片仍在使用传统实拍
    
    4. 未来展望
    - 5年内AI可能承担50%的后期工作
    - 演员可能会和"数字替身"共存
    - 真正创意工作不会被取代
    """
    
    transcript = sample_transcript
    print("   ✓ 转写完成（示例数据）")
    
    # 4. 提取洞察
    print("\n🔍 步骤4: AI 提取核心洞察...")
    # 实际使用时请取消注释
    # insights = extract_insights(transcript)
    
    # 使用模拟洞察
    insights = {
        "洞察1": {
            "point": "AI视频生成质量已接近实拍",
            "evidence": "Sora、Runway等工具生成的视频在技术上已很难区分",
            "analysis": "这意味着基础的视频制作岗位将受到冲击"
        },
        "洞察2": {
            "point": "电影行业对AI态度分化",
            "evidence": "有人欢迎有人抵制，好莱坞已有罢工抗议",
            "analysis": "短期内会有阵痛，但行业会找到平衡点"
        },
        "洞察3": {
            "point": "创意工作不会被取代",
            "evidence": "AI擅长执行但缺乏真正的创意和情感",
            "analysis": "未来的电影人需要学会与AI协作"
        }
    }
    print("   ✓ 洞察提取完成")
    
    # 5. 生成公众号文章
    print("\n✍️  步骤5: 生成公众号文章...")
    article = generate_brief_article(episode['title'], transcript)
    
    if article:
        print("   ✓ 文章生成完成!\n")
        print("=" * 50)
        print("📄 生成的文章:")
        print("=" * 50)
        print(article)
        
        # 保存到文件
        output_dir = os.path.join(config.DOWNLOAD_DIR, "articles")
        os.makedirs(output_dir, exist_ok=True)
        
        filename = f"article_{datetime.now().strftime('%Y%m%d')}.md"
        filepath = os.path.join(output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"# {episode['title']}\n\n")
            f.write(f"**来源**: 硅谷101 | {episode['pub_date']}\n\n")
            f.write("---\n\n")
            f.write(article)
        
        print(f"\n💾 文章已保存到: {filepath}")
    else:
        print("   ✗ 文章生成失败")
    
    print("\n" + "=" * 50)
    print("✅ 完成!")
    print("=" * 50)


if __name__ == "__main__":
    main()
