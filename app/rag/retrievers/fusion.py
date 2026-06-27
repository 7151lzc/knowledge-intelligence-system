def reciprocal_rank_fusion(
    bm25_results,
    vector_results,
    k=60
):
    scores = {}

    for rank, doc in enumerate(bm25_results):

        doc_id = doc["id"]

        scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank)

    for rank, doc in enumerate(vector_results):

        doc_id = doc["id"]

        scores[doc_id] = scores.get(doc_id, 0) + 1 / (k + rank)

    return scores