from typing import List
import numpy as np


def recall_at_k(
    retrieved_chunks: List[str],
    gold_chunk: str,
    k: int = 5
) -> float:
    """
    判断正确chunk是否出现在TopK
    """

    top_k = retrieved_chunks[:k]

    for chunk in top_k:
        if gold_chunk.strip() in chunk:
            return 1.0

    return 0.0


def mrr(
    retrieved_chunks: List[str],
    gold_chunk: str
) -> float:
    """
    Mean Reciprocal Rank
    """

    for idx, chunk in enumerate(retrieved_chunks):

        if gold_chunk.strip() in chunk:
            rank = idx + 1
            return 1.0 / rank

    return 0.0


def cosine_similarity(
    vec1,
    vec2
):
    """
    余弦相似度
    """

    vec1 = np.array(vec1)
    vec2 = np.array(vec2)

    return np.dot(vec1, vec2) / (
        np.linalg.norm(vec1) *
        np.linalg.norm(vec2)
    )


def faithfulness(
    answer: str,
    context: str
) -> float:
    """
    V1简化版忠诚度

    答案中的关键词是否出现在context
    """

    answer_words = set(answer.split())

    context_words = set(context.split())

    overlap = answer_words.intersection(context_words)

    if len(answer_words) == 0:
        return 0.0

    return len(overlap) / len(answer_words)

def compute_metrics(trace: dict):
    """
    RAG基础评估指标
    """

    retrieved = trace.get("retrieved_chunks", [])
    answer = trace.get("answer", "")
    ground_truth = trace.get("ground_truth", "")

    # Recall@k（简化版）
    recall = 1.0 if retrieved else 0.0

    # MRR（简化版）
    mrr = 1.0 if retrieved and retrieved[0] else 0.0

    # Faithfulness（简单版本）
    faithfulness = 1.0 if ground_truth in answer else 0.0

    return {
        "recall_at_5": recall,
        "mrr": mrr,
        "faithfulness": faithfulness
    }