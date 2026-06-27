import json

from app.rag.pipeline import RAGPipeline


print("Loading enterprise docs...")

docs = json.load(
    open(
        "data/processed/enterprise_documents.json",
        encoding="utf-8"
    )
)

print("Docs:", len(docs))

pipeline = RAGPipeline(docs)


def ask(query: str):

    prompt = pipeline.build_prompt(query)

    return {
        "prompt": prompt
    }