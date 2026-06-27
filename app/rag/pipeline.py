from app.rag.retrievers.hybrid_retriever import HybridRetriever


class RAGPipeline:

    def __init__(self, docs):

        self.retriever = HybridRetriever(docs)

    def retrieve(self, query, top_k=5):
        """
        返回检索到的文档
        """
        return self.retriever.retrieve(
            query=query,
            top_k=top_k
        )

    def build_context(self, docs):
        """
        docs -> context
        """
        return "\n\n".join(
            d["content"]
            for d in docs
        )

    def build_prompt(self, query):

        docs = self.retrieve(query)

        context = self.build_context(docs)

        prompt = f"""
你是企业知识库助手。

请严格依据【资料】回答问题。

要求：

1. 只能依据资料回答。
2. 如果资料不足，请回答："知识库中未找到相关内容。"
3. 不允许补充自己的知识。
4. 回答尽量简洁准确。

====================

资料：

{context}

====================

问题：

{query}

====================

回答：
"""

        return prompt, docs