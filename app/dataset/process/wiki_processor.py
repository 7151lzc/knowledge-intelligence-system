import re


def clean_wiki_text(text: str) -> str:
    """
    企业级Wiki清洗层
    """

    if not text:
        return ""

    # 1. 去HTML标签
    text = re.sub(r"<.*?>", " ", text)

    # 2. 去wiki引用 <ref>xxx</ref>
    text = re.sub(r"<ref.*?>.*?</ref>", " ", text, flags=re.S)

    # 3. 去{{模板}}
    text = re.sub(r"\{\{.*?\}\}", " ", text)

    # 4. 去文件/图片标记
    text = re.sub(r"\[\[File:.*?\]\]", " ", text)

    # 5. 去多余markdown/符号
    text = text.replace("'''", "")
    text = text.replace("''", "")

    # 6. 去连续空格
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def chunk_text(text, max_len=300, overlap=50):

    sentences = text.split("。")

    chunks = []
    current = ""

    for s in sentences:
        s = s.strip()
        if not s:
            continue

        if len(current) + len(s) <= max_len:
            current += s + "。"
        else:
            chunks.append(current.strip())
            current = s + "。"

    if current:
        chunks.append(current.strip())

    return chunks