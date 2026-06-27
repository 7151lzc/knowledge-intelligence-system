import bz2
import xml.etree.ElementTree as ET


def extract_text_from_wiki_dump(path, max_docs=1000):
    """
    企业级 wiki dump 解析器（修复版）
    """

    docs = []

    print("📦 loading wiki dump...")

    with bz2.open(path, "rb") as f:
        context = ET.iterparse(f, events=("end",))

        for event, elem in context:

            # ✅ 正确判断 page
            if elem.tag.endswith("page"):

                title = ""
                text = ""

                # ✅ 正确结构：title在page下
                for child in elem:

                    if child.tag.endswith("title"):
                        title = child.text or ""

                    if child.tag.endswith("revision"):
                        for sub in child:
                            if sub.tag.endswith("text"):
                                text = sub.text or ""

                # 过滤空内容
                if text and len(text.strip()) > 200:
                    docs.append({
                        "doc_id": title,
                        "title": title,
                        "content": text[:2000],
                        "source": "wiki_dump"
                    })

                elem.clear()

                if len(docs) >= max_docs:
                    break

    print(f"✅ extracted docs: {len(docs)}")

    return docs