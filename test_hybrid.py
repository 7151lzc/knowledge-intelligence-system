import json

from app.rag.retrievers.hybrid_retriever import HybridRetriever

docs = json.load(
    open(
        "data/processed/enterprise_documents.json",
        encoding="utf-8"
    )
)

retriever = HybridRetriever(docs)

query = "数据治理实施过程"

results = retriever.retrieve(
    query,
    top_k=5
)

for i, r in enumerate(results):

    print("\n")
    print("=" * 50)

    print(i)

    print(r["content"][:500])