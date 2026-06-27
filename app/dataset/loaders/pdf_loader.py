import os
import pdfplumber


def load_pdf_folder(folder_path):
    docs = []

    for filename in os.listdir(folder_path):

        if not filename.endswith(".pdf"):
            continue

        path = os.path.join(folder_path, filename)

        text = ""

        try:
            with pdfplumber.open(path) as pdf:

                for page in pdf.pages:

                    page_text = page.extract_text()

                    if page_text:
                        text += page_text + "\n"

            docs.append({
                "doc_id": filename,
                "title": filename,
                "content": text,
                "source": "pdf"
            })

        except Exception as e:

            print("error:", filename, e)

    return docs