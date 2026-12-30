from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

if __name__ == "__main__":
    load_dotenv()
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    index = FAISS.load_local(
        "data/index", embeddings, allow_dangerous_deserialization=True
    )

    questions = [
        "Kiedy wynajmujący musi zwrócić kaucję?",
        "Czy najemca moze wypowiedzieć umowę na czas określony?",
        "Kto płaci za drobne naprawy w mieszkaniu?",
    ]

    for question in questions:
        print(question)
        results = index.similarity_search_with_score(question, k=4)
        for doc, score in results:
            print(score, doc.metadata)
            print(doc.page_content[:200])
