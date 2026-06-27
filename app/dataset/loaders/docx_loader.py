import os
from docx import Document


def load_docx_folder(folder_path):

    docs = []

    for filename in os.listdir(folder_path):

        if not (
            filename.endswith(".docx")
            or filename.endswith(".doc")
        ):
            continue

        path = os.path.join(folder_path, filename)

        try:

            doc = Document(path)

            text = "\n".join(
                p.text
                for p in doc.paragraphs
            )

            docs.append({
                "doc_id": filename,
                "title": filename,
                "content": text,
                "source": "docx"
            })

        except Exception as e:

            print("error:", filename, e)

    return docs