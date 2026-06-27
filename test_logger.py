from app.logging.retrieval_logger import log_retrieval

log_retrieval(
    query="什么是RAG",
    retrieved_chunks=[
        "RAG是一种检索增强生成技术",
        "RAG结合了向量检索和LLM"
    ],
    scores=[
        0.91,
        0.84
    ],
    answer="RAG是一种结合检索与生成的方法"
)

print("log saved")