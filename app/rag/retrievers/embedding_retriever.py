from sentence_transformers import SentenceTransformer
import numpy as np


class EmbeddingRetriever:

    def __init__(self, docs):
        self.docs = docs

        print("Loading embedding model...")

        self.model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

        self.texts = [d["content"] for d in docs]
        self.embeddings = self.model.encode(self.texts, normalize_embeddings=True)

    def search(self, query, top_k=5):

        q_emb = self.model.encode([query], normalize_embeddings=True)[0]

        scores = np.dot(self.embeddings, q_emb)

        idxs = np.argsort(-scores)[:top_k]

        results = []

        for i in idxs:
            results.append({
                "id": self.docs[i]["id"],
                "content": self.docs[i]["content"],
                "score": float(scores[i])
            })

        return results