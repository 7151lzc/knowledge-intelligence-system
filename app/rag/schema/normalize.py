def normalize_doc(doc):
    """
    企业级强制 schema 清洗
    """

    if isinstance(doc, str):
        return {
            "id": None,
            "content": doc,
            "metadata": {}
        }

    # 兼容旧字段 text / content
    content = doc.get("content") or doc.get("text") or ""

    return {
        "id": doc.get("id"),
        "content": content,
        "metadata": doc.get("metadata", {})
    }


def normalize_docs(docs):
    return [normalize_doc(d) for d in docs]