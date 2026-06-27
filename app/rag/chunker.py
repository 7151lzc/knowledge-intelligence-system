import uuid


def chunk_documents(
    docs,
    chunk_size=800,
    overlap=150
):
    chunks = []

    # 上传PDF时：传入的是字符串
    if isinstance(docs, str):

        text = docs

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunks.append({

                "id": str(uuid.uuid4()),

                "content": text[start:end],

                "metadata": {}

            })

            start += chunk_size - overlap

        return chunks

    # 原来的流程：传入documents
    for doc in docs:

        text = doc["text"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunks.append({

                "id": str(uuid.uuid4()),

                "content": text[start:end],

                "metadata": doc.get("metadata", {})

            })

            start += chunk_size - overlap

    return chunks