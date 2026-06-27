from sentence_transformers import SentenceTransformer


# 企业级 embedding模型（中文强）
model = SentenceTransformer("BAAI/bge-small-zh-v1.5")


def get_embedding(text: str):
    return model.encode(text, normalize_embeddings=True)