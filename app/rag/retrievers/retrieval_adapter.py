class RetrievalAdapter:

    @staticmethod
    def normalize(doc):
        """
        统一所有 retriever 输出格式
        """

        if isinstance(doc, str):
            return {
                "id": None,
                "content": doc,
                "metadata": {}
            }

        if isinstance(doc, dict):
            return {
                "id": doc.get("id"),
                "content": doc.get("content") or doc.get("text", ""),
                "metadata": doc.get("metadata", {})
            }

        return {
            "id": None,
            "content": str(doc),
            "metadata": {}
        }

    @staticmethod
    def normalize_list(docs):
        return [RetrievalAdapter.normalize(d) for d in docs]