import json
from pathlib import Path
from datetime import datetime

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "retrieval_logs.jsonl"


def log_retrieval(
    query,
    retrieved_chunks,
    scores,
    answer,

    retrieval_time_ms=0,
    rerank_time_ms=0,
    llm_time_ms=0,

    recall_at_5=None,
    mrr=None,

    tenant_id="default",
    user_id="anonymous",
    session_id="unknown"
):

    record = {
        "timestamp": datetime.now().isoformat(),

        "tenant_id": tenant_id,
        "user_id": user_id,
        "session_id": session_id,

        "query": query,

        "retrieved_chunks": retrieved_chunks,
        "scores": scores,

        "answer": answer,

        "retrieval_time_ms": retrieval_time_ms,
        "rerank_time_ms": rerank_time_ms,
        "llm_time_ms": llm_time_ms,

        "recall_at_5": recall_at_5,
        "mrr": mrr
    }

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False))
        f.write("\n")