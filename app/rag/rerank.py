from sentence_transformers import CrossEncoder


# 企业级 rerank模型（中文+英文）
reranker = CrossEncoder("BAAI/bge-reranker-base")


def rerank(query, docs, top_k=5):

    if not docs:
        return []

    pairs = [(query, doc) for doc in docs]

    scores = reranker.predict(pairs)

    ranked = sorted(zip(docs, scores), key=lambda x: x[1], reverse=True)

    return [doc for doc, _ in ranked[:top_k]]