from app.evaluation.metrics import compute_metrics

trace = {
    "retrieved_chunks": ["RAG是一种检索增强生成"],
    "answer": "RAG是一种检索增强生成技术",
    "ground_truth": "RAG是一种检索增强生成技术"
}

m1 = compute_metrics(trace)
m2 = compute_metrics(trace)

print(m1)
print(m2)