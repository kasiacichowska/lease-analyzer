from functools import lru_cache

from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings


@lru_cache
def get_index():
    load_dotenv()
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    index = FAISS.load_local(
        "data/index", embeddings, allow_dangerous_deserialization=True
    )

    return index


def search_law(query, k=4):
    results = get_index().similarity_search_with_score(
        query, k=k, filter={"type": "law"}, fetch_k=200
    )

    return results


def search_judgments(query, k=3):
    results = get_index().similarity_search_with_score(
        query, k=k, filter={"type": "judgment"}, fetch_k=200
    )

    return results


def format_law(results):
    law = []
    for doc, score in results:
        law.append(
            f"[{doc.metadata['source']}, {doc.metadata['article']}]\n{doc.page_content}"
        )

    if not law:
        law.append("No relevant results found.")

    return "\n\n".join(law)


def format_judgments(results):
    judgments = []
    for doc, score in results:
        judgments.append(
            f"[{doc.metadata['court']}, sygn. {doc.metadata['case_number']}, {doc.metadata['date']}]\n{doc.page_content}"
        )

    if not judgments:
        judgments.append("No relevant results found.")

    return "\n\n".join(judgments)


if __name__ == "__main__":
    ques = "Kiedy wynajmujący musi zwrócić kaucję?"

    print(format_law(search_law(ques)))
    print("===")
    print(format_judgments(search_judgments(ques)))
