from rank_bm25 import BM25Okapi
import jieba


class BM25Retriever:

    def __init__(self, docs):
        """
        docs: [
            {
                "id": ...,
                "content": ...,
                "metadata": ...
            }
        ]
        """

        self.docs = docs

        self.corpus = []

        for d in docs:

            text = d.get("content", "")

            self.corpus.append(
                self._tokenize(text)
            )

        self.bm25 = BM25Okapi(self.corpus)

    def _tokenize(self, text: str):

        return list(jieba.cut(text))

    def retrieve(self, query: str, top_k: int = 10):

        tokenized_query = self._tokenize(query)

        scores = self.bm25.get_scores(
            tokenized_query
        )

        ranked = sorted(
            zip(self.docs, scores),
            key=lambda x: x[1],
            reverse=True
        )

        results = []

        for d, s in ranked[:top_k]:

            results.append({
                "id": d.get("id"),
                "content": d.get("content", ""),
                "metadata": d.get("metadata", {}),
                "score": float(s)
            })

        return results