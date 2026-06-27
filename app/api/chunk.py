# app/api/chunk.py

import json
from fastapi import APIRouter, HTTPException

router = APIRouter()

print("Loading chunk documents...")

with open(
    "data/processed/enterprise_documents.json",
    encoding="utf-8"
) as f:
    docs = json.load(f)

print("Chunk docs:", len(docs))


@router.get("/chunk")
def get_chunk(title: str, chunk: int):
    """
    查看某一个chunk原文
    """

    for doc in docs:

        meta = doc.get("metadata", {})

        if (
            meta.get("title") == title
            and meta.get("chunk_index") == chunk
        ):

            return {
                "title": title,
                "chunk": chunk,
                "content": doc.get("content", "")
            }

    raise HTTPException(
        status_code=404,
        detail="Chunk not found"
    )


@router.get("/document")
def get_document(title: str):
    """
    查看整个文档（按chunk顺序拼接）
    """

    result = []

    for doc in docs:

        meta = doc.get("metadata", {})

        if meta.get("title") == title:

            result.append(doc)

    if not result:

        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    result.sort(
        key=lambda x: x["metadata"]["chunk_index"]
    )

    text = "\n\n".join(
        d["content"]
        for d in result
    )

    return {
        "title": title,
        "content": text
    }


@router.get("/documents")
def list_documents():
    """
    返回知识库所有文档
    """

    files = {}

    for doc in docs:

        meta = doc["metadata"]

        title = meta["title"]

        if title not in files:

            files[title] = {
                "title": title,
                "chunks": 0
            }

        files[title]["chunks"] += 1

    return sorted(
        files.values(),
        key=lambda x: x["title"]
    )