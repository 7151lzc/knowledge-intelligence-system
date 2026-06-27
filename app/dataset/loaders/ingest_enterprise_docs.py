import json
import os

from app.dataset.loaders.pdf_loader import load_pdf_folder
from app.dataset.loaders.docx_loader import load_docx_folder

from app.dataset.process.wiki_processor import (
    clean_wiki_text,
    chunk_text
)


def run():

    documents = []

    documents.extend(
        load_pdf_folder("data/raw/pdf")
    )

    documents.extend(
        load_docx_folder("data/raw/docx")
    )

    processed = []

    for doc in documents:

        text = clean_wiki_text(doc["content"])

        chunks = chunk_text(text)

        for idx, chunk in enumerate(chunks):

            processed.append(
                {
                    "id": f"{doc['doc_id']}_{idx}",
                    "content": chunk,
                    "metadata": {
                        "doc_id": doc["doc_id"],
                        "chunk_index": idx,
                        **doc["metadata"]
                    }
                }
            )

    os.makedirs("data/processed", exist_ok=True)

    with open(
        "data/processed/enterprise_documents.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            processed,
            f,
            ensure_ascii=False,
            indent=2
        )

    print("✅ documents:", len(processed))


if __name__ == "__main__":
    run()