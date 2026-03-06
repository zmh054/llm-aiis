import re
import json


pattern_a = re.compile(r'^\([a-z]\)')
pattern_1 = re.compile(r'^\(\d+\)')
pattern_i = re.compile(r'^\([ivx]+\)')


def chunk_article(article):

    lines = article["content"].split("\n")

    chunks = []
    buffer = []

    current_id = article["article_number"]

    for line in lines:

        if pattern_a.match(line):
            if buffer:
                chunks.append({
                    "id": current_id,
                    "text": "\n".join(buffer)
                })
                buffer = []

            current_id = f'{article["article_number"]}{line[:3]}'

        buffer.append(line)

    if buffer:
        chunks.append({
            "id": current_id,
            "text": "\n".join(buffer)
        })

    return chunks


def build_chunks(article_json):

    chunks = []

    for article in article_json:
        chunks.extend(chunk_article(article))

    return chunks


if __name__ == "__main__":

    with open("data/ccar25_articles.json", "r", encoding="utf-8") as f:
        articles = json.load(f)

    chunks = build_chunks(articles)

    print(f"生成 {len(chunks)} 个chunk")

    with open("data/ccar25_chunks.json", "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)