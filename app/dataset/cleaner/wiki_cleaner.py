import re


def clean_wiki_text(text: str) -> str:

    if not text:
        return ""

    # 1. 去掉 wiki 模板 {{...}}
    text = re.sub(r"\{\{.*?\}\}", "", text, flags=re.DOTALL)

    # 2. 去引用 <ref>...</ref>
    text = re.sub(r"<ref.*?>.*?</ref>", "", text, flags=re.DOTALL)

    # 3. 去单独 <ref>
    text = re.sub(r"<ref.*?>", "", text)

    # 4. 去 HTML 标签
    text = re.sub(r"<.*?>", "", text)

    # 5. 去表格符号 |xxx=
    text = re.sub(r"\|\s*\w+\s*=", "", text)

    # 6. 去多余空白
    text = re.sub(r"\s+", " ", text)

    # 7. 去 wiki category / file残留
    text = re.sub(r"\[\[Category:.*?\]\]", "", text)

    # 8. 去链接 [[xxx|yyy]]
    text = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", r"\1", text)

    return text.strip()