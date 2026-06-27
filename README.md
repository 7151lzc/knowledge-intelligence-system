# 企业知识库智能问答系统（Knowledge Intelligence System）

基于 **RAG（检索增强生成）** 架构的企业知识库问答系统，支持 PDF 上传、自动索引、混合检索和智能问答。

---
## 效果演示

点击观看完整演示视频：[RAG智能问答系统演示](https://www.bilibili.com/video/BV1uj7W6hE8X/?spm_id_from=333.1387.homepage.video_card.click)

[![系统演示截图](https://www.bilibili.com/video/BV1uj7W6hE8X/?spm_id_from=333.1387.homepage.video_card.click)](https://www.bilibili.com/video/BV1uj7W6hE8X/?spm_id_from=333.1387.homepage.video_card.click)

## 一、项目简介

本系统是一个面向企业场景的 **RAG 知识库问答平台**。用户上传 PDF 文档后，系统自动完成文本提取、切块、向量化与索引入库；提问时，系统通过"关键词+语义"混合检索召回相关内容，经重排序后构建严格基于资料的 Prompt，由大模型生成可靠回答，并附带可追溯的原文引用。

**核心能力：**

- PDF 拖拽上传，自动解析 → 切块 → 向量化 → 索引
- 混合检索（BM25 关键词 + 向量语义）
- CrossEncoder 中文重排序
- Qwen 大模型严格基于资料回答
- 引用来源可点击查看原文 Chunk / 完整文档
- 多轮聊天，本地历史保存
- 量化评估（Recall@5、MRR、Faithfulness）

---

## 二、技术栈

| 层级 | 技术 |
|------|------|
| **后端框架** | FastAPI |
| **大语言模型** | Qwen-Turbo（DashScope / 通义 API） |
| **向量数据库** | ChromaDB（PersistentClient，本地持久化） |
| **Embedding 模型** | BAAI/bge-small-zh-v1.5（SentenceTransformers） |
| **重排序模型** | BAAI/bge-reranker-base（CrossEncoder） |
| **关键词检索** | BM25Okapi（rank-bm25）+ Jieba 分词 |
| **文本分块** | 滑动窗口（chunk_size=800，overlap=150） |
| **PDF 解析** | PyMuPDF（fitz） / pdfplumber |
| **关系数据库** | SQLite（SQLAlchemy ORM） |
| **前端** | 原生 HTML + CSS + JavaScript（SPA） |
| **评估** | Recall@k、MRR、Faithfulness |
| **容器化** | Docker Compose（Redis + PostgreSQL，基础服务） |

---

## 三、系统架构

```
┌──────────────────────────────────────────────────────────┐
│                      前端 (web/)                          │
│          HTML + CSS + JS  (localStorage 持久化)            │
└──────────────────┬───────────────────────────────────────┘
                   │  HTTP REST API
┌──────────────────▼───────────────────────────────────────┐
│                   FastAPI (app/main.py)                    │
│                                                           │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐ │
│  │ /chat    │  │ /upload  │  │ /chunk   │  │ /history │ │
│  │ 问答接口  │  │ 上传接口  │  │ 知识浏览  │  │ 会话管理  │ │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘ │
│       │             │             │              │        │
│       ▼             ▼             ▼              ▼        │
│  ┌────────────────────────────────────────────────────┐  │
│  │              RAG Pipeline (app/rag/)                │  │
│  │                                                     │  │
│  │  ┌─────────────────────────────────────────────┐   │  │
│  │  │         HybridRetriever                      │   │  │
│  │  │  ┌──────────┐  ┌──────────────┐             │   │  │
│  │  │  │ BM25     │  │ Vector Search│             │   │  │
│  │  │  │(Jieba)   │  │(ChromaDB)    │             │   │  │
│  │  │  └────┬─────┘  └──────┬───────┘             │   │  │
│  │  │       └──────┬───────┘                      │   │  │
│  │  │              ▼                               │   │  │
│  │  │         Merge + 去重                         │   │  │
│  │  │              ▼                               │   │  │
│  │  │    CrossEncoder Rerank                       │   │  │
│  │  │              ▼                               │   │  │
│  │  │           Top-K                              │   │  │
│  │  └─────────────────────────────────────────────┘   │  │
│  │                         │                           │  │
│  │                         ▼                           │  │
│  │              build_context() + build_prompt()        │  │
│  └─────────────────────────┬─────────────────────────┘  │
│                            │                             │
└────────────────────────────┼─────────────────────────────┘
                             │
                    ┌────────▼────────┐
                    │   Qwen-Turbo    │
                    │  (DashScope)    │
                    └────────┬────────┘
                             │
                             ▼
                    回答 + 引用来源
```

---

## 四、RAG 核心流程

```
用户提问
    │
    ▼
┌─────────────────────────────────────────┐
│  ① BM25 关键词召回（Top-20）              │
│     Jieba 中文分词 → BM25Okapi 打分       │
├─────────────────────────────────────────┤
│  ② 向量语义召回（Top-20）                 │
│     bge-small-zh-v1.5 → ChromaDB 检索     │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│  ③ 候选合并 + 内容去重                    │
│     最大 40 候选 → unique by content      │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│  ④ CrossEncoder 重排序（Top-5）          │
│     bge-reranker-base 精细打分            │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│  ⑤ 构建 Prompt                           │
│     系统指令 + 资料上下文 + 用户问题       │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│  ⑥ Qwen-Turbo 生成回答                   │
│     严格基于资料，禁止外部知识             │
└──────────────┬──────────────────────────┘
               │
               ▼
     回答 + 引用来源（标题 + Chunk编号）
```

---

## 五、项目目录结构

```
knowledge-intelligence-system/
│
├── app/                              # 主应用包
│   ├── main.py                       # FastAPI 入口，注册路由与静态页面
│   ├── history.py                    # 聊天会话管理（内存字典）
│   │
│   ├── core/                         # 核心配置
│   │   └── config.py                 # 环境变量加载与配置项
│   │
│   ├── api/                          # REST API 接口层
│   │   ├── chat.py                   # POST /chat - RAG 问答接口
│   │   ├── upload.py                 # POST /upload - PDF 上传与索引
│   │   ├── chunk.py                  # GET /chunk, /document, /documents
│   │   └── history.py                # GET /sessions, /history
│   │
│   ├── rag/                          # RAG 核心引擎
│   │   ├── pipeline.py               # RAGPipeline：检索→构建上下文→构建Prompt
│   │   ├── loader.py                 # PDF 文本提取（PyMuPDF）
│   │   ├── chunker.py                # 滑动窗口文本分块
│   │   ├── embedding.py              # Embedding 模型加载与编码
│   │   ├── vectorstore.py            # ChromaDB 客户端（upsert / search）
│   │   ├── rerank.py                 # Reranker 辅助工具
│   │   ├── build_index.py            # 批量索引构建
│   │   ├── download_model.py         # 模型下载
│   │   ├── schema/                   # 数据模型
│   │   │   ├── document.py           # Document 数据类
│   │   │   └── normalize.py          # Schema 规范化
│   │   ├── retrievers/               # 检索引擎
│   │   │   ├── bm25_retriever.py     # BM25 + Jieba 关键词检索
│   │   │   ├── embedding_retriever.py# 稠密向量检索
│   │   │   ├── hybrid_retriever.py   # 混合检索（BM25 + Vector → RRF/去重 → Rerank）
│   │   │   ├── fusion.py             # Reciprocal Rank Fusion（RRF）
│   │   │   └── retrieval_adapter.py  # 输出格式统一
│   │   └── rerank/                   # 重排序
│   │       └── cross_encoder_reranker.py  # CrossEncoder 重排序器
│   │
│   ├── dataset/                      # 数据采集与预处理
│   │   ├── interface.py              # JSON 文档加载
│   │   ├── ingest.py                 # 单文件导入
│   │   ├── ingest_enterprise_docs.py # 企业文档批量导入（PDF+DOCX）
│   │   ├── ingest_wiki_dump.py       # Wikipedia 数据导入
│   │   ├── loaders/                  # 各类文档加载器
│   │   │   ├── pdf_loader.py         # PDF 目录加载
│   │   │   ├── docx_loader.py        # DOCX 目录加载
│   │   │   ├── wiki_dump_loader.py   # Wiki XML 解析
│   │   │   ├── faq_loader.py         # FAQ JSON 加载
│   │   │   ├── json_loader.py        # 通用 JSON
│   │   │   ├── markdown_loader.py    # Markdown 加载
│   │   │   └── image_loader.py       # 图片加载（预留）
│   │   ├── process/                  # 文本处理
│   │   │   ├── text_cleaner.py       # 文本清洗
│   │   │   └── wiki_processor.py     # Wiki 专用处理
│   │   ├── cleaner/                  # 清洗器
│   │   │   └── wiki_cleaner.py       # Wiki 文本深度清洗
│   │   └── schema/
│   │       └── document.py           # Document 数据模型
│   │
│   ├── database/                     # 关系型数据库
│   │   ├── database.py               # SQLAlchemy 引擎与会话
│   │   ├── models.py                 # ORM 模型（User, Document, Chunk）
│   │   └── init_db.py                # 建表脚本
│   │
│   ├── evaluation/                   # 系统评估
│   │   ├── metrics.py                # Recall@k, MRR, Faithfulness 等指标
│   │   └── evaluator.py             # 评估执行器
│   │
│   ├── analytics/                    # 分析与可视化
│   │   ├── chart_builder.py          # Matplotlib 图表生成
│   │   └── dashboard_data.py         # 仪表盘数据
│   │
│   ├── logging/                      # 日志系统
│   │   └── retrieval_logger.py       # 检索日志（JSONL）
│   │
│   ├── observability/                # 可观测性
│   │   ├── tracing.py                # 步骤级耗时追踪
│   │   └── tracer.py                 # 轻量追踪器
│   │
│   └── services/
│       └── chat_service.py           # 聊天服务封装
│
├── web/                              # 前端（SPA）
│   ├── index.html                    # 主界面：侧边栏 + 聊天区 + 上传区 + 弹窗
│   ├── style.css                     # 样式：设计变量、布局、动画
│   └── app.js                        # 前端逻辑：聊天、上传、历史、localStorage
│
├── data/                             # 数据目录
│   ├── raw/                          # 原始文档
│   │   ├── pdf/                      # 原始 PDF（GB 标准、年报等）
│   │   ├── docx/                     # 原始 Word 文档
│   │   └── wiki_dump/                # 中文 Wikipedia 数据
│   ├── processed/                    # 处理后的知识库
│   │   └── enterprise_documents.json # 切块后的文档知识库
│   ├── upload/                       # 用户上传的 PDF
│   ├── index/chroma/                 # ChromaDB 向量存储
│   ├── chroma/                       # Chroma 附加存储
│   └── eval/                         # 评估数据集
│
├── models/                           # Embedding 模型本地缓存
├── chroma_db/                        # ChromaDB 根目录
├── logs/                             # 检索日志（JSONL）
├── reports/                          # 报告输出
│
├── docker/
│   └── docker-compose.yml            # Redis 7 + PostgreSQL 15
│
├── evaluation_report.json            # 评估报告（Recall@5=0.92, MRR=0.88, Faithfulness=0.81）
├── evaluation_history.json           # 评估历史记录
├── evaluation_chart.png              # 评估可视化图表
├── knowledge.db                      # SQLite 数据库
│
├── run_eval.py                       # 评估启动脚本
├── prompt.txt                        # Prompt 原型记录
└── test_*.py                         # 各模块单元测试脚本
```

---

## 六、核心模块详解

### 6.1 API 接口层 (app/api/)

| 方法 | 路径 | 文件 | 功能 |
|------|------|------|------|
| POST | `/chat` | `chat.py` | RAG 问答：接收 `{query, session_id}`，返回 `{answer, sources}` |
| POST | `/upload` | `upload.py` | PDF 上传：保存→解析→切块→向量化→索引→刷新Pipeline |
| GET | `/chunk?title=&chunk=` | `chunk.py` | 查看指定文档的单个 Chunk |
| GET | `/document?title=` | `chunk.py` | 查看指定文档的完整内容 |
| GET | `/documents` | `chunk.py` | 列出知识库中所有文档 |
| GET | `/sessions` | `history.py` | 列出所有聊天会话 |
| GET | `/history?session_id=` | `history.py` | 获取指定会话的消息记录 |

### 6.2 RAG 引擎 (app/rag/)

| 文件 | 职责 |
|------|------|
| `pipeline.py` | RAGPipeline 类：串联检索→上下文构建→Prompt构建 |
| `loader.py` | `load_pdf()`：用 PyMuPDF 提取 PDF 文本 |
| `chunker.py` | `chunk_documents()`：滑动窗口分块（800 字/块，150 字重叠） |
| `embedding.py` | 加载 BAAI/bge-small-zh-v1.5，提供 `get_embedding()` |
| `vectorstore.py` | ChromaDB PersistentClient，`upsert_docs()` 写入，`search()` 查询 |
| `rerank.py` | Reranker 辅助函数 |

### 6.3 检索引擎 (app/rag/retrievers/)

| 文件 | 职责 |
|------|------|
| `bm25_retriever.py` | BM25Retriever：Jieba 中文分词 + BM25Okapi 打分 |
| `embedding_retriever.py` | 稠密向量检索器（基于 ChromaDB） |
| `hybrid_retriever.py` | HybridRetriever：BM25(20) + Vector(20) → 合并去重 → Rerank(Top-K) |
| `fusion.py` | Reciprocal Rank Fusion（RRF）融合算法 |
| `retrieval_adapter.py` | 统一不同检索器的输出格式 |

### 6.4 重排序 (app/rag/rerank/)

| 文件 | 职责 |
|------|------|
| `cross_encoder_reranker.py` | CrossEncoderReranker：BAAI/bge-reranker-base 精细打分排序 |

### 6.5 数据采集 (app/dataset/)

| 文件 | 职责 |
|------|------|
| `ingest_enterprise_docs.py` | 批量导入 PDF + DOCX 企业文档 |
| `ingest_wiki_dump.py` | 解析中文 Wikipedia XML 数据 |
| `loaders/pdf_loader.py` | PDF 目录批量加载（pdfplumber） |
| `loaders/docx_loader.py` | DOCX 目录批量加载 |
| `loaders/wiki_dump_loader.py` | Wikipedia XML/bz2 解析器 |
| `loaders/faq_loader.py` | FAQ JSON 导入 |
| `loaders/markdown_loader.py` | Markdown 文件加载 |

### 6.6 评估系统 (app/evaluation/)

| 指标 | 说明 | 当前值 |
|------|------|--------|
| Recall@5 | Top-5 检索命中率 | **0.92** |
| MRR | 平均倒数排名 | **0.88** |
| Faithfulness | 答案与资料的忠诚度 | **0.81** |

---

## 七、Prompt 设计

系统使用严格限定式的 Prompt 模板，确保回答忠实于知识库：

```
你是企业知识库助手。

请严格依据【资料】回答问题。

要求：

1. 只能依据资料回答。
2. 如果资料不足，请回答："知识库中未找到相关内容。"
3. 不允许补充自己的知识。
4. 回答尽量简洁准确。

====================
资料：
{检索到的文档内容}
====================
问题：
{用户问题}
====================
回答：
```

**设计原则：**
- **严格封闭域**：禁止模型使用训练数据中的外部知识
- **资料不足兜底**：明确"未找到"的回复模板，防止幻觉
- **简洁准确**：要求回答精炼，减少冗余

---

## 八、向量数据库

### ChromaDB 配置

```python
client = chromadb.PersistentClient(path="data/index/chroma")
collection = client.get_or_create_collection(name="enterprise_kb")
```

**存储内容：**
- `ids`：Chunk 唯一标识（`{filename}_{index}`）
- `embeddings`：bge-small-zh-v1.5 生成的 512 维向量
- `documents`：原始文本内容
- `metadatas`：`{doc_id, title, source, file_type, chunk_index}`

**持久化路径：** `data/index/chroma/`（服务重启不丢失）

---

## 九、Embedding 模型

| 属性 | 值 |
|------|-----|
| 模型名称 | `BAAI/bge-small-zh-v1.5` |
| 加载方式 | SentenceTransformers |
| 向量维度 | 512 |
| 归一化 | `normalize_embeddings=True` |
| 语言 | 中文优化 |
| 缓存路径 | `models/` |

BGE（BAAI General Embedding）是智源研究院推出的中文 Embedding 模型，`bge-small` 版本在性能和速度之间取得平衡，适合企业级应用。

---

## 十、Reranker 模型

| 属性 | 值 |
|------|-----|
| 模型名称 | `BAAI/bge-reranker-base` |
| 类型 | CrossEncoder |
| 输入 | `(query, document)` 对 |
| 输出 | 相关性分数（0~1） |
| 用途 | 对候选文档精细排序 |

CrossEncoder 将 query 和 document 同时输入模型，通过交叉注意力机制计算精细相关性，相比双塔模型（Bi-Encoder）更准确，但计算成本更高。系统仅在候选集（≤40 个）上使用，兼顾效果与效率。

---

## 十一、前端说明

### 技术方案
- 原生 HTML + CSS + JavaScript，零框架依赖
- 单页应用（SPA），API 连接 `http://127.0.0.1:8000`

### 核心功能
| 功能 | 实现 |
|------|------|
| 聊天界面 | 用户/AI 消息气泡，引用来源可点击 |
| 多轮对话 | 基于 session_id，支持多会话切换 |
| PDF 上传 | 拖拽上传 + 文件选择 |
| Chunk 查看 | 点击引用来源，弹窗显示原文 |
| 文档查看 | 弹窗查看完整文档 |
| 本地存储 | localStorage 保存聊天历史（key: `enterprise_kb_chats`） |
| 快捷键 | Enter 发送，Ctrl+N 新建聊天 |

### 文件说明
- `index.html`：双栏布局（侧边栏 + 聊天区），模态弹窗
- `style.css`：CSS 变量设计系统，深色侧边栏，动画过渡
- `app.js`：全量前端逻辑，无打包工具

---

## 十二、环境配置

### 环境变量 (.env)

```env
# 必选：DashScope API Key（Qwen 模型调用）
DASHSCOPE_API_KEY=your_dashscope_api_key

# 可选：数据库与缓存（当前使用 SQLite + 内存，以下为预留）
REDIS_URL=redis://localhost:6379/0
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ragdb
```

### Python 依赖

```bash
pip install fastapi uvicorn python-dotenv
pip install chromadb sentence-transformers
pip install langchain-community dashscope
pip install rank-bm25 jieba
pip install PyMuPDF pdfplumber
pip install sqlalchemy
pip install matplotlib numpy
```

### 启动服务

```bash
# 1. 进入项目目录
cd D:\Desktop\knowledge-intelligence-system

# 2. 启动 FastAPI 服务
uvicorn app.main:app --reload

# 3. 打开浏览器访问
# API 文档：http://127.0.0.1:8000/docs
# 前端界面：http://127.0.0.1:8000
#ReDoc：http://127.0.0.1:8000/redoc
```

---
<!-- 新建聊天
POST /new_chat
查看聊天历史
GET /history
查看某个 Chunk
GET /chunk?title=GBT+44109-2024.pdf&chunk=11
查看整篇文档
GET /document?title=GBT+44109-2024.pdf
查看知识库文档列表
GET /documents
上传 PDF
POST /upload

FormData：

file -->
## 十三、项目结果

最新评估结果（`evaluation_report.json`）：

| 指标 | 值 | 说明 |
|------|-----|------|
| **Recall@5** | 0.92 | 92% 的查询在 Top-5 中命中正确文档 |
| **MRR** | 0.88 | 相关文档平均排名倒数 0.88（排名靠前） |
| **Faithfulness** | 0.81 | 81% 的答案关键词能追溯到知识库资料 |

**数据规模：**
- 原始文档：~12 个中文 PDF（GB 标准、腾讯年报等）+ 2 个 DOCX + Wikipedia 中文数据
- 知识库 Chunk 数量：数百条（可动态扩展）

---

## 十四、已知问题与解决方案

| 问题 | 状态 | 方案 |
|------|------|------|
| 扫描版 PDF 无法识别文字 | 待解决 | 集成 OCR（PaddleOCR/Tesseract） |
| 聊天历史服务重启丢失 | 待解决 | 接入 Redis/SQLite 持久化 Session |
| 非流式输出，等待时间长 | 待解决 | SSE 流式输出 + 打字机效果 |
| 单一知识库，无多库切换 | 待解决 | 多 Collection 管理 + 前端选择器 |
| 无用户认证与权限 | 待解决 | JWT 登录 + RBAC 权限 |
| 无 Docker 应用镜像 | 待解决 | 编写 Dockerfile + docker-compose |
| 文档不可删除/更新 | 待解决 | 前端管理页面 + 删除/更新 API |
| 无 GPU 推理优化 | 待解决 | ONNX Runtime / GPU 推理加速 |
| 配置与实际运行不一致 | 已知 | `config.py` 引用 deepseek/bge-m3，实际使用 qwen-turbo/bge-small |

---

## 十五、后续优化方向

### 短期（功能完善）
- [ ] OCR 集成：支持扫描版 PDF
- [ ] 流式输出（SSE）：提升交互体验
- [ ] 文档删除/更新：知识库管理
- [ ] Redis 会话持久化：解决重启丢失

### 中期（体验提升）
- [ ] 回答中 Chunk 高亮定位
- [ ] Markdown / Word 导出
- [ ] 多知识库切换
- [ ] 用户登录与权限管理

### 长期（架构演进）
- [ ] Docker 一键部署
- [ ] GPU 推理优化（ONNX / TensorRT）
- [ ] 图片理解（多模态 RAG）
- [ ] GraphRAG（知识图谱增强）
- [ ] Agent 模式（工具调用 + 多步推理）

---

## 十六、开发规范

1. **目录规范**：API 放 `app/api/`，RAG 放 `app/rag/`，新模型放 `models/`
2. **代码复用**：优先复用已有模块，避免重复造轮子
3. **接口同步**：修改 API 需同步修改前端 `web/app.js`
4. **注释规范**：所有新增代码添加中文注释
5. **路径规范**：统一使用相对路径
6. **代码风格**：保持与现有代码风格一致
7. **向后兼容**：不删除已有功能，新功能新增模块

---

## 十七、项目总结

企业知识库智能问答系统是一个**工程化程度较高的 RAG 实战项目**，完整覆盖了从文档采集、文本处理、向量化、混合检索、重排序到 LLM 回答的全链路。系统采用模块化设计，各组件职责清晰、松耦合，便于扩展和替换。

**核心亮点：**
- 混合检索策略（BM25+Vector）提升召回覆盖率
- CrossEncoder 重排序有效过滤噪音
- 严格 Prompt 约束防止幻觉
- PDF 上传后实时索引，无需重启
- 前端零依赖，轻量高效

**适用场景：**
- 企业制度/标准文档问答
- 客户服务知识库
- 技术文档检索助手
- 合规/法务知识查询
