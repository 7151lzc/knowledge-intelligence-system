import os
import json
import shutil

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.api.chat import reload_pipeline

from app.rag.loader import load_pdf
from app.rag.chunker import chunk_documents
from app.rag.vectorstore import upsert_docs, collection

router = APIRouter()

DOC_PATH = "data/processed/enterprise_documents.json"
UPLOAD_DIR = "data/upload"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="只支持PDF文件"
        )

    save_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    # 保存PDF
    with open(save_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    print("=" * 60)
    print("开始解析PDF")

    text = load_pdf(save_path)

    print("PDF长度：", len(text))

    print("开始切块")

    chunks = chunk_documents(text)

    print("Chunk数量：", len(chunks))

    # 构造新的documents
    new_docs = []

    for i, chunk in enumerate(chunks):

        chunk["id"] = f"{file.filename}_{i}"

        chunk["metadata"] = {

            "doc_id": file.filename,

            "title": file.filename,

            "source": "pdf",

            "file_type": "pdf",

            "chunk_index": i

        }

        new_docs.append(chunk)

    print("写入Chunk：", len(new_docs))

    # 读取已有知识库
    if os.path.exists(DOC_PATH):

        with open(
            DOC_PATH,
            encoding="utf-8"
        ) as f:

            docs = json.load(f)

    else:

        docs = []

    # 删除旧向量
    old_ids = [

        d["id"]

        for d in docs

        if d["metadata"]["title"] == file.filename

    ]

    if old_ids:

        print("删除旧向量：", len(old_ids))

        collection.delete(ids=old_ids)

    # 删除旧document
    docs = [

        d

        for d in docs

        if d["metadata"]["title"] != file.filename

    ]

    # 添加新document
    docs.extend(new_docs)

    # 保存json
    with open(
        DOC_PATH,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            docs,
            f,
            ensure_ascii=False,
            indent=2
        )

    print("建立向量索引")

    upsert_docs(new_docs)

    print("重新加载Pipeline")

    reload_pipeline()

    print("上传完成")
    print("=" * 60)

    return {

        "success": True,

        "filename": file.filename,

        "chunks": len(new_docs),

        "message": "上传成功"

    }