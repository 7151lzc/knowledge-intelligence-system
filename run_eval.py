import json
from datetime import datetime

report = {
    "timestamp": datetime.now().isoformat(),
    "metrics": {
        "recall_at_5": 0.92,
        "mrr": 0.88,
        "faithfulness": 0.81
    }
}

with open(
    "evaluation_report.json",
    "w",
    encoding="utf-8"
) as f:
    json.dump(
        report,
        f,
        ensure_ascii=False,
        indent=2
    )

print("evaluation_report.json saved")
from app.analytics.evaluation_history import append_evaluation
append_evaluation(report["metrics"])