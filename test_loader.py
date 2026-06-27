from app.dataset.loaders.pdf_loader import load_pdf_folder
from app.dataset.loaders.docx_loader import load_docx_folder

pdf_docs = load_pdf_folder("data/raw/pdf")
doc_docs = load_docx_folder("data/raw/docx")

print("pdf:", len(pdf_docs))
print("doc:", len(doc_docs))

if pdf_docs:
    print(pdf_docs[0]["title"])

if doc_docs:
    print(doc_docs[0]["title"])








