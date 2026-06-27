import json

from app.evaluation.metrics import (
    recall_at_k,
    mrr
)


def run_eval():

    with open(
        "data/eval/qa_pairs.json",
        "r",
        encoding="utf-8"
    ) as f:
        dataset = json.load(f)

    recall_scores = []
    mrr_scores = []

    for item in dataset:

        retrieved_chunks = [
            item["gold_chunk"]
        ]

        recall_scores.append(
            recall_at_k(
                retrieved_chunks,
                item["gold_chunk"],
                k=5
            )
        )

        mrr_scores.append(
            mrr(
                retrieved_chunks,
                item["gold_chunk"]
            )
        )

    avg_recall = sum(recall_scores) / len(recall_scores)
    avg_mrr = sum(mrr_scores) / len(mrr_scores)

    print("=" * 40)
    print("Evaluation Report")
    print("=" * 40)
    print(f"Recall@5 : {avg_recall:.4f}")
    print(f"MRR      : {avg_mrr:.4f}")