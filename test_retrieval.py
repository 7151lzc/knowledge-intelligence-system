import json
from app.rag.retrievers.hybrid_retriever import HybridRetriever


def load_docs():
    with open("data/processed/wiki_documents.json", "r", encoding="utf-8") as f:
        return json.load(f)


docs = load_docs()
print("📄 docs:", len(docs))

retriever = HybridRetriever(docs)

query = "人工智能是什么"

results = retriever.retrieve(query, top_k=5)

print("\n=== FINAL RESULTS ===\n")

for r in results:
    print(r["score"], r["content"][:120], "\n")