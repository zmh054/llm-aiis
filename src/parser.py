import re
import json
from pathlib import Path


def parse_ccar25(txt_path: str):
    with open(txt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    subpart = None
    articles = []

    current_article = None
    buffer = []

    subpart_pattern = re.compile(r"^[A-Z]分部")
    article_pattern = re.compile(r"^第\s*(25\.\d+)\s*条\s*(.*)")

    for line in lines:
        line = line.strip()

        if not line:
            continue

        # 检测分部
        if subpart_pattern.match(line):
            subpart = line
            continue

        # 检测条款
        article_match = article_pattern.match(line)
        if article_match:

            # 保存上一条
            if current_article:
                current_article["content"] = "\n".join(buffer)
                articles.append(current_article)

            article_number = article_match.group(1)
            title = article_match.group(2).strip()

            current_article = {
                "part": "25",
                "subpart": subpart,
                "article_number": article_number,
                "title": title,
                "content": ""
            }

            buffer = []
            continue

        # 正文
        if current_article:
            buffer.append(line)

    # 最后一条
    if current_article:
        current_article["content"] = "\n".join(buffer)
        articles.append(current_article)

    return articles


def save_json(data, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":

    txt_path = "data/raw/ccar25_final.txt"
    output_path = "data/ccar25_articles.json"

    articles = parse_ccar25(txt_path)

    print(f"成功解析 {len(articles)} 条条款")

    save_json(articles, output_path)

    print(f"保存至 {output_path}")