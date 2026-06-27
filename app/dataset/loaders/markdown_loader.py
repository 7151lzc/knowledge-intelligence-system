import uuid
from datetime import datetime


def load_markdown(path: str):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    return [{
        "doc_id": str(uuid.uuid4()),
        "source_type": "markdown",
        "title": path.split("\\")[-1],
        "content": text,
        "metadata": {
            "created_at": datetime.utcnow().isoformat(),
            "category": "docs",
            "user_id": None,
            "tenant_id": None
        }
    }]