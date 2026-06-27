# test_prompt.py

import json
from app.rag.pipeline import RAGPipeline

docs = json.load(
    open(
        "data/processed/enterprise_documents.json",
        encoding="utf-8"
    )
)

pipeline = RAGPipeline(docs)

prompt = pipeline.build_prompt(
    "数据治理实施过程包括哪些阶段"
)

print(prompt)