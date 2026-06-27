from app.rag.vectorstore import search

results = search(
    "数据治理实施过程",
    top_k=5
)

print("\n=== RESULTS ===\n")

for i, r in enumerate(results):

    print(f"[{i}]")
    print(r["content"][:500])
    print()