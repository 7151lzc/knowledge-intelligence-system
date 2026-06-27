from app.evaluation.failure_analysis import classify_failure

trace = {
    "retrieved_chunks": ["RAG是检索增强生成"],
    "reranked_chunks": ["RAG是检索增强生成"],
    "answer": "RAG是一种模型",
    "ground_truth": "RAG是检索增强生成"
}

print(classify_failure(trace))