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
    "城市数据治理过程有哪些"
)

print(prompt[:5000])





