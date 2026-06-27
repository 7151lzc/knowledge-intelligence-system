from app.dataset.loaders.pdf_loader import load_pdf
from app.rag.chunker import chunk_text
from app.rag.vectorstore import add_chunks


def ingest_file(path: str):
    print("🚀 ingestion start (enterprise mode)")

    doc = load_pdf(path)

    chunks = chunk_text(doc["content"])

    print(f"📄 raw docs: 1")
    print(f"✂️ chunks: {len(chunks)}")

    add_chunks(
        doc_id=doc["doc_id"],
        chunks=chunks,
        metadata=doc["metadata"]
    )


if __name__ == "__main__":
    ingest_file("data/test.pdf")