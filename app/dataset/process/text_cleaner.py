import re


def clean_wiki_text(text: str) -> str:

    if not text:
        return ""

    # wiki模板
    text = re.sub(r"\{\{.*?\}\}", "", text)

    # ref
    text = re.sub(r"<ref.*?>.*?</ref>", "", text)
    text = re.sub(r"<ref.*?/>", "", text)

    # file/image
    text = re.sub(r"\[\[File:.*?\]\]", "", text)

    # link
    text = text.replace("[[", "").replace("]]", "")

    # html comment
    text = re.sub(r"<!--.*?-->", "", text)

    # 多空格
    text = re.sub(r"\s+", " ", text)

    return text.strip()