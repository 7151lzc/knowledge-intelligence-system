import json
import uuid
from datetime import datetime


def load_json_docs(path: str):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    docs = []

    for item in data:
        docs.append({
            "doc_id": str(uuid.uuid4()),
            "source_type": "json",
            "title": str(item.get("id", "json_doc")),
            "content": json.dumps(item, ensure_ascii=False),
            "metadata": {
                "created_at": datetime.utcnow().isoformat(),
                "category": "business",
                "user_id": None,
                "tenant_id": None
            }
        })

    return docs