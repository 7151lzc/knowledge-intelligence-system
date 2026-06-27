import json
import os

from app.dataset.loaders.pdf_loader import load_pdf_folder
from app.dataset.process.wiki_processor import chunk_text


def run():

    documents = []

    print("loading pdfs...")

    pdf_docs = load_pdf_folder("data/raw/pdf")

    print("pdf docs:", len(pdf_docs))

    for doc in pdf_docs:

        chunks = chunk_text(doc["content"])

        for idx, chunk in enumerate(chunks):

            documents.append({
    "id": f"{doc['doc_id']}_{idx}",
    "content": chunk,
    "metadata": {
        "doc_id": doc["doc_id"],
        "title": doc["title"],
        "source": doc["source"],
        "file_type": "pdf",
        "chunk_index": idx
    }
})
    os.makedirs("data/processed", exist_ok=True)

    with open(
        "data/processed/enterprise_documents.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            documents,
            f,
            ensure_ascii=False,
            indent=2
        )

    print("documents:", len(documents))


if __name__ == "__main__":
    run()