from app.rag.retrievers.bm25_retriever import BM25Retriever
from app.rag.vectorstore import search
from app.rag.rerank.cross_encoder_reranker import CrossEncoderReranker


class HybridRetriever:

    def __init__(self, docs):

        print("Init BM25...")
        self.bm25 = BM25Retriever(docs)

        print("Init Reranker...")
        self.reranker = CrossEncoderReranker()

    def retrieve(
        self,
        query,
        top_k=5
    ):

        # BM25召回
        bm25_docs = self.bm25.retrieve(
            query,
            top_k=20
        )

        # 向量召回
        vector_docs = search(
            query,
            top_k=20
        )

        candidates = []

        # BM25
        for doc in bm25_docs:

            candidates.append({
                "content": doc["content"],
                "metadata": doc.get("metadata", {})
            })

        # Vector
        for doc in vector_docs:

            candidates.append({
                "content": doc["content"],
                "metadata": doc.get("metadata", {})
            })

        # 去重
        seen = set()
        unique_docs = []

        for d in candidates:

            text = d["content"]

            if text in seen:
                continue

            seen.add(text)
            unique_docs.append(d)

        # 中文Reranker
        reranked = self.reranker.rerank(
            query=query,
            docs=unique_docs,
            top_k=top_k
        )

        return reranked