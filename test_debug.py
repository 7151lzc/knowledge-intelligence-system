import json

from app.rag.retrievers.hybrid_retriever import HybridRetriever

docs = json.load(
    open(
        "data/processed/enterprise_documents.json",
        encoding="utf-8"
    )
)

retriever = HybridRetriever(docs)

results = retriever.retrieve(
    "数据治理实施过程包括哪些阶段",
    top_k=5
)

for i, r in enumerate(results):
    print("\n" + "="*80)
    print(i)
    print("="*80)
    print(r["content"])