from app.rag.schema.normalize import normalize_docs
import json

def load_docs(path: str):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return normalize_docs(data)