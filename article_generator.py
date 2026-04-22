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


def generate_brief_article(title: str, transcript: str) -> str:
    """生成简明扼要的公众号文章 - 核心洞察+分析+证据"""
    
    if not DASHSCOPE_API_KEY:
        raise ValueError("DASHSCOPE_API_KEY 未设置")
    
    dashscope.api_key = DASHSCOPE_API_KEY
    
    prompt = f"""你是一个资深的科技自媒体编辑。请根据以下播客内容，生成一篇简明扼要的微信公众号风格文章。

写作风格要求：
- 开门见山，直接给出核心观点
- 每个洞察用"### 洞察N"小标题
- 洞察下面直接跟证据和分析，不要车轱辘话
- 全文不超过 1200 字
- 微信风格：短句为主，不要大段引用

结构：
1. 一句话引入+节目背景
2. 3个核心洞察（每个约300字）
3. 一句话总结收尾

节目标题：{title}

播客转写（部分）：{transcript[:6000]}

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
            # 添加头部信息
            header = f"📻 **来源：硅谷101**\n\n"
            return header + article
        else:
            print(f"生成文章失败: {response.code}")
            return None
            
    except Exception as e:
        print(f"生成文章出错: {e}")
        return None


if __name__ == "__main__":
    print("文章生成模块测试")
