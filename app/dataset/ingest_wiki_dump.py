import json
import os
from app.dataset.loaders.wiki_dump_loader import extract_text_from_wiki_dump
from app.dataset.process.wiki_processor import clean_wiki_text, chunk_text


def run():
    path = "data/raw/wiki_dump/zhwiki-latest-pages-articles.xml.bz2"

    print("📦 loading wiki dump...")

    docs = extract_text_from_wiki_dump(path)

    processed = []

    for doc in docs:
        clean_text = clean_wiki_text(doc["content"])
        chunks = chunk_text(clean_text)

        for idx, c in enumerate(chunks):

            processed.append({
                "doc_id": doc.get("doc_id", "unknown"),
                "chunk_id": f"{doc.get('doc_id','unknown')}_{idx}",
                "content": c,

                "metadata": {
                    "source": "wiki_dump",
                    "title": doc.get("title"),
                    "extra": {}
                }
            })

    os.makedirs("data/processed", exist_ok=True)

    out_path = "data/processed/wiki_documents.json"

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(processed, f, ensure_ascii=False, indent=2)

    print(f"✅ documents created: {len(processed)}")
    print(f"📁 saved to {out_path}")


if __name__ == "__main__":
    run()