import json
import re
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def clean_kc(text):
    clean_text = []
    for line in text.splitlines():
        if "Dziennik Ustaw" not in line and line.strip():
            clean_text.append(line.strip())
    result = "\n".join(clean_text).replace("-\n", "")

    end = result.find("DZIAŁ II")
    if end != -1:
        result = result[:end]

    return result


def split_articles(text, source):
    documents = []
    articles = re.split(r"\n(?=Art\. \d+(?:\[\d+\])?[a-z]*\.)", text)

    for article in articles:
        if article.startswith("Art."):
            doc = Document(
                page_content=article,
                metadata={
                    "type": "law",
                    "source": source,
                    "article": " ".join(article.split()[:2]),
                },
            )
            documents.append(doc)
    return documents


def load_law_documents():
    # ustawa o lokatorach
    with open("data/law/ustawa_o_ochronie_praw_lokatorow.txt", encoding="utf-8") as f:
        text_lok = f.read()
    text_lok = text_lok.replace("\xa0", " ")
    start = text_lok.find("Art. 1.")
    text_lok = text_lok[start:]

    # kodeks cywilny
    with open("data/law/kc_najem.txt", encoding="utf-8") as f:
        text_kc = f.read()
    text_kc = clean_kc(text_kc)

    # kodeks cywilny klauzule
    with open("data/law/kc_klauzule.txt", encoding="utf-8") as f:
        text_kc_klauzule = f.read()
    text_kc_klauzule = clean_kc(text_kc_klauzule)

    return (
        split_articles(text_lok, "Ustawa o ochronie praw lokatorów")
        + split_articles(text_kc, "Kodeks cywilny")
        + split_articles(text_kc_klauzule, "Kodeks cywilny")
    )


def load_judgment_documents():
    documents = []
    for path in Path("data/judgments").glob("*.json"):
        with open(path, encoding="utf-8") as f:
            record = json.load(f)
            doc = Document(
                page_content=record["text"],
                metadata={
                    "type": "judgment",
                    "case_number": record["case_number"],
                    "court": record["court"],
                    "date": record["date"],
                    "id": record["id"],
                },
            )
            documents.append(doc)
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    return splitter.split_documents(documents)


if __name__ == "__main__":
    docs = load_law_documents()
    print(len(docs))
    for doc in docs[:3]:
        print(doc.metadata)
    chunks = load_judgment_documents()
    print(len(chunks))
    print(chunks[0].metadata)
