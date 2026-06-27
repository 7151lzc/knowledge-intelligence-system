import json
import matplotlib.pyplot as plt


def build_chart():

    with open(
        "evaluation_report.json",
        "r",
        encoding="utf-8"
    ) as f:

        report = json.load(f)

    metrics = report["metrics"]

    names = [
        "Recall",
        "MRR",
        "Faithfulness"
    ]

    values = [
        metrics["recall_at_5"],
        metrics["mrr"],
        metrics["faithfulness"]
    ]

    plt.figure(figsize=(6, 4))

    plt.bar(
        names,
        values
    )

    plt.ylim(0, 1)

    plt.title(
        "RAG Evaluation Metrics"
    )

    plt.savefig(
        "evaluation_chart.png"
    )

    print(
        "evaluation_chart.png saved"
    )


if __name__ == "__main__":
    build_chart()