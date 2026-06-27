# AGENT.md

# 企业知识库问答系统（Knowledge Intelligence System）

## 一、项目介绍

这是一个基于 **FastAPI + RAG + Qwen + ChromaDB** 的企业知识库问答系统。

系统支持：

* PDF上传
* 自动解析PDF
* 自动切块
* 自动建立Embedding
* 自动建立Chroma向量索引
* Hybrid Retrieval（BM25+Vector）
* BGE CrossEncoder重排序
* Qwen回答
* 查看引用Chunk
* 查看完整原文
* 多轮聊天
* 本地聊天历史保存

这是一个典型的RAG项目。

---

# 二、技术栈

Backend

* FastAPI
* LangChain
* DashScope(Qwen)
* ChromaDB
* SentenceTransformers
* BAAI/bge-base-zh-v1.5
* BAAI/bge-reranker-base
* Jieba
* rank-bm25
* PyPDF

Frontend

* HTML
* CSS
* JavaScript

---

# 三、项目目录（重要）

app/

主要业务代码

### app/main.py

FastAPI入口

负责：

* 注册Router
* 静态页面
* 启动整个系统

---

app/api/

所有接口

### chat.py

聊天接口

负责：

* 调用Pipeline
* 调用Qwen
* 返回回答
* 返回引用来源
* 管理聊天Session
* reload_pipeline()

---

### upload.py

上传PDF接口

流程：

上传PDF

↓

保存到data/upload

↓

解析PDF

↓

切块

↓

写入enterprise_documents.json

↓

删除旧向量

↓

建立Embedding

↓

写入Chroma

↓

刷新Pipeline

---

### chunk.py

知识查看接口

包括：

GET /chunk

查看单个Chunk

GET /document

查看整个文档

GET /documents

查看所有知识库文档

---

app/rag/

整个RAG系统

---

loader.py

负责：

读取PDF

输出文本

目前使用：

PyPDF

函数：

load_pdf()

---

chunker.py

负责：

把长文本切块

目前：

chunk_size=800

overlap=150

输出：

[
{
content,
metadata
}
]

---

embedding.py

负责：

加载Embedding模型

模型：

BAAI/bge-base-zh-v1.5

函数：

get_embedding()

---

vectorstore.py

负责：

Chroma数据库

包括：

upsert_docs()

search()

PersistentClient()

---

pipeline.py

整个RAG流程

负责：

build_context()

build_prompt()

返回：

Prompt

引用Docs

---

retrievers/

检索模块

---

bm25_retriever.py

负责：

BM25关键词检索

Jieba分词

rank_bm25

---

hybrid_retriever.py

负责：

Hybrid Retrieval

流程：

BM25

*

Vector Search

↓

Merge

↓

去重

↓

CrossEncoder Rerank

↓

TopK

---

rerank/

---

cross_encoder_reranker.py

负责：

CrossEncoder重排序

模型：

BAAI/bge-reranker-base

---

data/

所有数据

raw/

原始PDF

upload/

用户上传PDF

processed/

enterprise_documents.json

切块后的知识库

index/chroma/

Chroma数据库

---

web/

前端

index.html

style.css

app.js

---

models/

Embedding模型缓存

---

# 四、RAG流程

用户提问

↓

Hybrid Retriever

↓

BM25

*

Vector Search

↓

Merge

↓

CrossEncoder

↓

Top5

↓

Prompt

↓

Qwen

↓

Answer

↓

引用来源

---

# 五、Prompt设计

目前Prompt：

只能依据资料回答。

如果资料没有答案，

必须回答：

知识库中未找到相关内容。

禁止使用模型自身知识。

---

# 六、Embedding模型

BAAI/bge-base-zh-v1.5

用途：

向量检索

---

# 七、Reranker模型

BAAI/bge-reranker-base

用途：

中文CrossEncoder重排序

---

# 八、聊天历史

后端：

Session

前端：

localStorage

---

# 九、上传流程

上传PDF

↓

load_pdf()

↓

chunk_documents()

↓

upsert_docs()

↓

reload_pipeline()

↓

立即可搜索

无需重启

---

# 十、Agent工作原则

如果需要修改项目：

请遵守：

① 尽量保持现有目录结构。

② 不随意删除已有代码。

③ 不修改已经工作的功能。

④ 新功能尽量新增模块。

⑤ 如果修改接口，需要同步修改前端。

⑥ 保持代码风格一致。

---

# 十一、项目文档要求

如果生成项目文档，应包含：

1. 项目简介

2. 技术栈

3. 系统架构图

4. RAG流程图

5. 项目目录说明

6. 每个Python文件作用

7. 检索流程

8. Prompt设计

9. 向量数据库

10. Embedding模型

11. Reranker模型

12. FastAPI接口说明

13. 前端说明

14. 运行方式

15. 环境配置

16. 项目结果

17. 遇到的问题

18. 解决方案

19. 后续优化方向

20. 项目总结

---

# 十二、开发规范

新增代码：

优先复用已有模块。

新增API：

放到app/api。

新增RAG功能：

放到app/rag。

新增模型：

放到models。

所有路径使用相对路径。

所有新增代码添加中文注释。

---

# 十三、当前项目状态

当前已完成：

✅ Hybrid Retrieval

✅ BM25

✅ Chroma

✅ Embedding

✅ CrossEncoder

✅ Prompt

✅ 引用来源

✅ 查看Chunk

✅ 查看整篇文档

✅ 上传PDF

✅ 自动建索引

✅ 多轮聊天

✅ 本地聊天历史

下一步建议：

* OCR（扫描PDF）
* Markdown导出
* Word导出
* 登录权限
* Redis Session
* Docker部署
* 多知识库切换
* 文档删除
* 文档更新
* Chunk高亮
* 流式输出
* 引用高亮定位
* GPU推理优化
