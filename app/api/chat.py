import json
import os

from dotenv import load_dotenv
from fastapi import APIRouter
from pydantic import BaseModel
from langchain_community.chat_models import ChatTongyi

from app.rag.pipeline import RAGPipeline

load_dotenv()

router = APIRouter()

print("Loading enterprise docs...")

with open(
    "data/processed/enterprise_documents.json",
    encoding="utf-8"
) as f:
    docs = json.load(f)

print("Docs:", len(docs))

pipeline = RAGPipeline(docs)


def reload_pipeline():
    """
    上传PDF后重新加载知识库
    """

    global docs
    global pipeline

    with open(
        "data/processed/enterprise_documents.json",
        encoding="utf-8"
    ) as f:

        docs = json.load(f)

    pipeline = RAGPipeline(docs)

    print("知识库已刷新，共", len(docs), "Chunks")


llm = ChatTongyi(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    model="qwen-turbo"
)


class ChatRequest(BaseModel):
    query: str
    session_id: str | None = None


@router.post("/chat")
def chat(req: ChatRequest):

    # RAG检索
    prompt, docs = pipeline.build_prompt(req.query)

    # LLM回答
    response = llm.invoke(prompt)

    # 引用来源
    sources = []

    seen = set()

    for d in docs:

        meta = d.get("metadata", {})

        title = meta.get("title", "")
        chunk = meta.get("chunk_index", -1)

        key = (title, chunk)

        if key in seen:
            continue

        seen.add(key)

        sources.append({

            "title": title,

            "chunk": chunk

        })

    return {

        "session_id": req.session_id,

        "query": req.query,

        "answer": response.content,

        "sources": sources

    }