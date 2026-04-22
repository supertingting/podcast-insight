# 结构化洞察模板

这个模板生成可直接复制到微信公众号的HTML格式文章。

## generate_structured_article()

**用途**：生成结构化洞察风格的公众号文章（HTML格式）

**参数**：
- `topic`: 文章主题
- `key_points`: 核心要点

**输出格式**：
- `<h2>` 用于段落标题
- `<strong>` 加粗关键词
- `<hr>` 分隔大段落
- `<ul><li>` 列表
- 结尾互动引导

**结构**：
1. h2 引入（带出问题/悬念）
2. 3个 h2 小标题段落
3. h2 行动建议
4. 结尾互动问题

---

## 使用示例

```python
from article_generator import generate_structured_article

topic = 'AI对电影行业的影响'
key_points = '''
1. AI视频工具突破
2. 好莱坞态度分化
3. 创意工作不可替代
'''

article = generate_structured_article(topic, key_points)
print(article)
```

---

## 输出示例

```html
<h2>引入标题</h2>
<p>段落内容...</p>
<hr>
<h2>小标题1</h2>
<p>内容...</p>
<hr>
<h2>小标题2</h2>
<p>内容...</p>
<hr>
<h2>💡 行动建议</h2>
<ul>
<li>建议1</li>
<li>建议2</li>
<li>建议3</li>
</ul>
<hr>
<p>互动问题？<strong>欢迎留言</strong> 👇</p>
```