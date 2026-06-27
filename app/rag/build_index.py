import json

from app.rag.vectorstore import upsert_docs


def run():

    with open(
        "data/processed/enterprise_documents.json",
        "r",
        encoding="utf-8"
    ) as f:

        docs = json.load(f)

    print("loading docs...")
    print("docs:", len(docs))

    upsert_docs(docs)

    print("🚀 index build complete")


if __name__ == "__main__":
    run()