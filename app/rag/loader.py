import fitz
import re


def clean_text(text: str) -> str:
    """
    清洗 PDF 提取文本
    """

    if not text:
        return ""

    # 去掉多余空格
    text = re.sub(r"[ \t]+", " ", text)

    # 去掉连续空行
    text = re.sub(r"\n{2,}", "\n", text)

    # 去掉行尾空格
    text = re.sub(r" *\n *", "\n", text)

    return text.strip()


def load_pdf(file_path: str):

    doc = fitz.open(file_path)

    texts = []

    for page in doc:

        text = page.get_text("text")

        text = clean_text(text)

        texts.append(text)

    doc.close()

    return "\n".join(texts)