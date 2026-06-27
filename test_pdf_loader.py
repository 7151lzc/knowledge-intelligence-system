from app.dataset.loaders.pdf_loader import load_pdf_folder

docs = load_pdf_folder("data/raw/pdf")

print("docs:", len(docs))

for d in docs[:3]:
    print("=" * 50)
    print(d["title"])
    print(d["content"][:500])