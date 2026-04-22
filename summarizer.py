"""AI 总结模块 - 通义千问"""
import dashscope
from dashscope import Generation
from config import DASHSCOPE_API_KEY, SUMMARY_MODEL


def summarize_text(text: str, prompt: str = None) -> str:
    """使用通义千问总结文本"""
    
    if not DASHSCOPE_API_KEY:
        raise ValueError("DASHSCOPE_API_KEY 未设置")
    
    dashscope.api_key = DASHSCOPE_API_KEY
    
    if not prompt:
        prompt = """你是一个专业的科技播客内容分析师。请仔细阅读以下播客转写文本，提取核心洞察。

要求：
1. 提取 3-5 个核心洞察
2. 每个洞察需要包含：洞察点、证据/引用、分析
3. 语言简洁有力，适合微信公众号阅读
4. 保持中立客观

转写文本："""
    
    try:
        response = Generation.call(
            model=SUMMARY_MODEL,
            prompt=f"{prompt}\n\n{text}",
            max_tokens=4000,
            temperature=0.7
        )
        
        if response.status_code == 200:
            return response.output['choices'][0]['message']['content']
        else:
            print(f"总结失败: {response.code} - {response.message}")
            return None
            
    except Exception as e:
        print(f"总结出错: {e}")
        return None


def extract_insights(text: str) -> dict:
    """提取结构化洞察"""
    
    prompt = """你是一个专业的科技播客内容分析师。请仔细阅读以下播客转写文本，提取核心洞察并以 JSON 格式输出。

请按以下 JSON 格式输出：
{
  "episode_title": "节目标题",
  "核心洞察": [
    {
      "洞察点": "一句话概括洞察",
      "证据": "节目中提到的具体证据或引用",
      "分析": "对这个洞察的深入分析"
    }
  ],
  "金句": ["节目中出现的金句"],
  "延伸阅读": ["节目中提到的书籍、文章、人物等"]
}

只输出 JSON，不要其他内容。转写文本："""
    
    if not DASHSCOPE_API_KEY:
        raise ValueError("DASHSCOPE_API_KEY 未设置")
    
    dashscope.api_key = DASHSCOPE_API_KEY
    
    try:
        response = Generation.call(
            model=SUMMARY_MODEL,
            prompt=f"{prompt}\n\n{text}",
            max_tokens=4000,
            temperature=0.7,
            result_format='message'
        )
        
        if response.status_code == 200:
            content = response.output['choices'][0]['message']['content']
            # 尝试解析 JSON
            import json
            import re
            
            # 尝试提取 JSON
            json_match = re.search(r'\{[\s\S]*\}', content)
            if json_match:
                return json.loads(json_match.group())
            return {"raw": content}
        else:
            print(f"提取洞察失败: {response.code}")
            return None
            
    except Exception as e:
        print(f"提取洞察出错: {e}")
        return None


if __name__ == "__main__":
    # 测试
    test_text = "这是测试文本..."
    print("总结模块测试")
