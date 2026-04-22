"""
微信公众号文章发布模块
"""
import requests
import time
from typing import Optional


class WeChatPublisher:
    """微信公众号文章发布器"""
    
    def __init__(self, appid: str, appsecret: str):
        self.appid = appid
        self.appsecret = appsecret
        self.access_token = None
        self.token_expires_at = 0
    
    def get_access_token(self) -> str:
        """获取 access_token"""
        # 如果 token 还没过期，直接返回
        if self.access_token and time.time() < self.token_expires_at:
            return self.access_token
        
        url = f"https://api.weixin.qq.com/cgi-bin/token"
        params = {
            "grant_type": "client_credential",
            "appid": self.appid,
            "secret": self.appsecret
        }
        
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
        
        if "access_token" in data:
            self.access_token = data["access_token"]
            # 提前5分钟过期
            self.token_expires_at = time.time() + data["expires_in"] - 300
            return self.access_token
        else:
            raise Exception(f"获取 access_token 失败: {data}")
    
    def create_draft(self, title: str, content: str, 
                     author: str = "", 
                     digest: str = "",
                     content_source_url: str = "",
                     thumb_media_id: str = "") -> Optional[str]:
        """
        创建草稿箱文章
        
        参数：
        - title: 标题
        - content: 正文（HTML格式）
        - author: 作者
        - digest: 摘要
        - content_source_url: 原文链接
        - thumb_media_id: 封面图片 media_id（可选）
        
        返回：media_id
        """
        token = self.get_access_token()
        
        url = f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={token}"
        
        articles = [{
            "title": title,
            "author": author,
            "content": content,
            "digest": digest,
            "content_source_url": content_source_url,
        }]
        
        if thumb_media_id:
            articles[0]["thumb_media_id"] = thumb_media_id
        
        response = requests.post(url, json={"articles": articles}, timeout=10)
        data = response.json()
        
        if "media_id" in data:
            print(f"✅ 草稿创建成功! media_id: {data['media_id']}")
            return data["media_id"]
        else:
            print(f"❌ 创建草稿失败: {data}")
            return None
    
    def publish_draft(self, media_id: str) -> bool:
        """
        发布草稿箱文章
        
        参数：
        - media_id: 草稿的 media_id
        
        返回：是否成功
        """
        token = self.get_access_token()
        
        url = f"https://api.weixin.qq.com/cgi-bin/freepublish/submit?access_token={token}"
        
        response = requests.post(url, json={"media_id": media_id}, timeout=10)
        data = response.json()
        
        if data.get("errcode") == 0:
            print(f"✅ 文章发布成功!")
            return True
        else:
            print(f"❌ 发布失败: {data}")
            return False
    
    def upload_thumb(self, thumb_path: str) -> Optional[str]:
        """
        上传封面图片
        
        参数：
        - thumb_path: 图片本地路径
        
        返回：thumb_media_id
        """
        token = self.get_access_token()
        
        url = f"https://api.weixin.qq.com/cgi-bin/material/add_material?access_token={token}&type=image"
        
        files = {"media": open(thumb_path, "rb")}
        
        response = requests.post(url, files=files, timeout=30)
        data = response.json()
        
        if "media_id" in data:
            print(f"✅ 封面上传成功! media_id: {data['media_id']}")
            return data["media_id"]
        else:
            print(f"❌ 封面上传失败: {data}")
            return None
    
    def create_and_publish(self, title: str, content: str,
                           author: str = "",
                           digest: str = "",
                           thumb_path: str = None) -> bool:
        """
        一键创建并发布文章
        """
        # 如果有封面，先上传
        thumb_media_id = None
        if thumb_path:
            thumb_media_id = self.upload_thumb(thumb_path)
        
        # 创建草稿
        media_id = self.create_draft(
            title=title,
            content=content,
            author=author,
            digest=digest,
            thumb_media_id=thumb_media_id
        )
        
        if not media_id:
            return False
        
        # 发布（可选，如果只想存草稿可以不调）
        # return self.publish_draft(media_id)
        
        return True


def convert_markdown_to_html(markdown_text: str) -> str:
    """
    简单的 Markdown 转 HTML（仅支持基本格式）
    """
    import re
    
    html = markdown_text
    
    # 标题
    html = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.+)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^# (.+)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
    
    # 加粗
    html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
    
    # 斜体
    html = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html)
    
    # 列表
    html = re.sub(r'^- (.+)$', r'<li>\1</li>', html, flags=re.MULTILINE)
    html = re.sub(r'^(\d+)\. (.+)$', r'<li>\2</li>', html, flags=re.MULTILINE)
    
    # 换行
    html = html.replace('\n\n', '</p><p>')
    
    # 包裹
    html = f'<p>{html}</p>'
    
    # 清理空标签
    html = re.sub(r'<p></p>', '', html)
    
    return html


if __name__ == "__main__":
    # 使用示例
    # 请替换为你的 AppID 和 AppSecret
    WECHAT_APPID = "your_appid_here"
    WECHAT_APPSECRET = "your_appsecret_here"
    
    publisher = WeChatPublisher(WECHAT_APPID, WECHAT_APPSECRET)
    
    # 示例文章
    title = "AI正在颠覆电影行业"
    content = "<h2>核心观点</h2><p>AI视频生成技术正逐渐逼近传统实拍...</p>"
    
    # 创建草稿
    media_id = publisher.create_draft(title, content, author="你的名字")
    print(f"草稿 media_id: {media_id}")
