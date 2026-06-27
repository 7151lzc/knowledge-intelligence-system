from app.evaluation.metrics import *

retrieved = [
    "员工享有10天带薪年假",
    "员工可申请病假",
    "公司实行弹性工作制"
]

gold = "员工享有10天带薪年假"

print("Recall@5:", recall_at_k(retrieved, gold))
print("MRR:", mrr(retrieved, gold))