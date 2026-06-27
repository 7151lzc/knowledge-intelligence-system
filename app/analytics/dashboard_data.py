import json


def load_dashboard_data():

    with open(
        "evaluation_report.json",
        "r",
        encoding="utf-8"
    ) as f:

        report = json.load(f)

    return {
        "recall":
            report["metrics"]["recall_at_5"],

        "mrr":
            report["metrics"]["mrr"],

        "faithfulness":
            report["metrics"]["faithfulness"]
    }


if __name__ == "__main__":
    print(load_dashboard_data())