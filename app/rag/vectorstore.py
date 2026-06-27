import chromadb

from app.rag.embedding import get_embedding

client = chromadb.PersistentClient(
    path="data/index/chroma"
)

collection = client.get_or_create_collection(
    name="enterprise_kb"
)


def upsert_docs(docs):

    ids = []
    embeddings = []
    documents = []
    metadatas = []

    for doc in docs:

        text = doc["content"]

        if not text.strip():
            continue

        emb = get_embedding(text).tolist()

        ids.append(doc["id"])

        embeddings.append(emb)

        documents.append(text)

        metadatas.append(
            doc.get("metadata", {})
        )

    collection.upsert(
        ids=ids,
        embeddings=embeddings,
        documents=documents,
        metadatas=metadatas
    )

    print("indexed:", len(ids))


def search(query, top_k=5):

    query_emb = get_embedding(query).tolist()

    results = collection.query(
        query_embeddings=[query_emb],
        n_results=top_k
    )

    docs = results["documents"][0]

    metas = results["metadatas"][0]

    output = []

    for doc, meta in zip(docs, metas):

        output.append({
            "content": doc,
            "metadata": meta
        })

    return output