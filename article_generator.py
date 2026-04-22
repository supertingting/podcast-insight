"""公众号文章生成器"""
import dashscope
from dashscope import Generation
from config import DASHSCOPE_API_KEY, SUMMARY_MODEL


def generate_wechat_article(title: str, transcript: str, insights: dict = None) -> str:
    """生成微信公众号风格文章"""
    
    if not DASHSCOPE_API_KEY:
        raise ValueError("DASHSCOPE_API_KEY 未设置")
    
    dashscope.api_key = DASHSCOPE_API_KEY
    
    prompt = f"""你是一个资深的科技自媒体编辑。请根据以下播客内容，生成一篇微信公众号风格的文章。

要求：
1. 标题吸引力强，适合传播
2. 开场白简短有力，直接切入主题
3. 提炼 3-4 个核心洞察，每个洞察下要有具体证据和分析
4. 语言风格：专业但不死板，有观点但不过度偏激
5. 结尾要有互动性（引导评论、点赞、转发）
6. 全文控制在 1500-2000 字

节目标题：{title}

播客转写（部分）：{transcript[:8000]}

请生成文章："""
    
    try:
        response = Generation.call(
            model=SUMMARY_MODEL,
            prompt=prompt,
            max_tokens=3000,
            temperature=0.7,
            result_format='message'
        )
        
        if response.status_code == 200:
            return response.output['choices'][0]['message']['content']
        else:
            print(f"生成文章失败: {response.code}")
            return None
            
    except Exception as e:
        print(f"生成文章出错: {e}")
        return None


def generate_original_article(topic: str, key_points: str) -> str:
    """
    生成原创风格的公众号文章
    - 保留结构化模板（洞察+分析+建议）
    - 但用个人原创的语气，不提任何来源
    
    参数：
    - topic: 文章主题/核心话题
    - key_points: 核心要点（从播客提取，但不说来自播客）
    """
    
    if not DASHSCOPE_API_KEY:
        raise ValueError("DASHSCOPE_API_KEY 未设置")
    
    dashscope.api_key = DASHSCOPE_API_KEY
    
    prompt = f"""你是一个资深的科技博主。请根据以下主题和核心要点，写一篇微信公众号风格的原创文章。

要求：
1. 用第一人称"我"的语气，完全像个人原创
2. 不要提任何"播客""节目""嘉宾""来源"等字眼
3. 保留以下结构：
   - 一句话场景引入
   - 核心观点（结论先说）
   - 3个洞察（每个有观点+证据+分析）
   - 观点碰撞/讨论
   - 行动建议
   - 互动引导
4. 语言生动，有画面感，不是干巴巴的总结
5. 1000-1200字

主题：{topic}

核心要点：{key_points}

请生成文章："""
    
    try:
        response = Generation.call(
            model=SUMMARY_MODEL,
            prompt=prompt,
            max_tokens=2500,
            temperature=0.7,
            result_format='message'
        )
        
        if response.status_code == 200:
            article = response.output['choices'][0]['message']['content']
            return article
        else:
            print(f"生成文章失败: {response.code}")
            return None
            
    except Exception as e:
        print(f"生成文章出错: {e}")
        return None


def generate_brief_article(topic: str, key_points: str) -> str:
    """
    生成简明扼要的公众号文章 - 原创风格 + 结构化模板
    
    输出风格：
    - 完全第一人称"我"，像个人思考笔记
    - 禁止出现任何来源暗示
    - 禁止主持人式开场
    - 直接切入主题
    
    结构：
    - 一句话引入（带出话题）
    - 核心观点
    - 3个洞察（观点+为什么+我的看法）
    - 1句话行动建议
    - 互动问题
    """
    
    if not DASHSCOPE_API_KEY:
        raise ValueError("DASHSCOPE_API_KEY 未设置")
    
    dashscope.api_key = DASHSCOPE_API_KEY
    
    prompt = f"""你是一个资深的科技博主。请根据以下主题写一篇微信公众号原创文章。

【硬性要求 - 必须遵守】
1. 完全第一人称"我"，像个人思考笔记
2. 禁止出现任何来源暗示：不能提"播客""节目""嘉宾""我最近听到""有人说"等
3. 禁止开头加"大家好，我是"这种像主持人的开场
4. 直接切入主题，像写日记一样自然

【结构】
- 一句话引入（带出话题）
- 核心观点
- 3个洞察（观点+为什么+我的看法）
- 1句话行动建议
- 互动问题

主题：{topic}

核心要点：
{key_points}

请直接写文章："""
    
    try:
        response = Generation.call(
            model=SUMMARY_MODEL,
            prompt=prompt,
            max_tokens=2000,
            temperature=0.7,
            result_format='message'
        )
        
        if response.status_code == 200:
            return response.output['choices'][0]['message']['content']
        else:
            print(f"生成文章失败: {response.code}")
            return None
            
    except Exception as e:
        print(f"生成文章出错: {e}")
        return None


def generate_structured_article(topic: str, key_points: str) -> str:
    """
    生成结构化洞察风格的公众号文章
    
    结构：
    - 一句话引入
    - 核心观点
    - 3个洞察（观点+证据+分析）
    - 观点碰撞
    - 行动建议
    - 互动引导
    """
    
    if not DASHSCOPE_API_KEY:
        raise ValueError("DASHSCOPE_API_KEY 未设置")
    
    dashscope.api_key = DASHSCOPE_API_KEY
    
    prompt = f"""你是一个资深的科技自媒体编辑。请根据以下主题，生成一篇微信公众号风格文章。

【结构要求】
- 一句话场景引入
- 核心观点（结论先说，加粗）
- 3个洞察，每个洞察包含：
  - 观点（一句话概括）
  - 证据（具体例子/数据）
  - 分析（深入解读）
- 观点碰撞/讨论
- 行动建议（3点）
- 互动引导

【格式要求】
- 洞察用 "### 洞察N ▸ 标题" 格式
- 证据用 "- **观点**"、"- **证据**"、"- **分析**" 列表
- 用 "---" 分隔大段落
- 行动建议前加 "💡"
- 结尾加互动问题
- 1000-1200字

主题：{topic}

核心要点：
{key_points}

请生成文章："""
    
    try:
        response = Generation.call(
            model=SUMMARY_MODEL,
            prompt=prompt,
            max_tokens=2500,
            temperature=0.7,
            result_format='message'
        )
        
        if response.status_code == 200:
            return response.output['choices'][0]['message']['content']
        else:
            print(f"生成文章失败: {response.code}")
            return None
            
    except Exception as e:
        print(f"生成文章出错: {e}")
        return None


if __name__ == "__main__":
    print("文章生成模块测试")
