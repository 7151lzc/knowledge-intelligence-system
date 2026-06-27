import json
from typing import List, Dict
import uuid
from datetime import datetime


def load_faq(path: str) -> List[Dict]:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    docs = []

    for item in data:
        text = f"""
Question: {item.get('question')}

Answer: {item.get('answer')}
"""

        docs.append({
            "doc_id": str(uuid.uuid4()),
            "source_type": "faq",
            "title": item.get("question", ""),
            "content": text,
            "metadata": {
                "category": item.get("category", "general"),
                "created_at": datetime.utcnow().isoformat(),
                "user_id": None,
                "tenant_id": None
            }
        })

    return docs