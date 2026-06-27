from app.rag.vectorstore import search
from app.rag.rerank import rerank

query = "什么是人工智能"

docs = search(query, top_k=20)

print("\n=== BEFORE RERANK ===")
print(docs[:5])

reranked = rerank(query, docs, top_k=5)

print("\n=== AFTER RERANK ===")
print(reranked)