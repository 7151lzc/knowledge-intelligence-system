from app.evaluation.report import generate_report


path = generate_report(
    recall=0.92,
    mrr=0.88,
    faithfulness=0.81
)

print(path)