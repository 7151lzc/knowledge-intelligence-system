from app.evaluation.faithfulness import (
    faithfulness_score
)

contexts = [
    "RAG结合向量检索与大语言模型",
    "RAG用于提升问答准确率"
]

answer = "RAG结合向量检索与大语言模型"

score = faithfulness_score(
    answer,
    contexts
)

print("Faithfulness:", score)