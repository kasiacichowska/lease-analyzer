from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from rag.loaders import load_law_documents, load_judgment_documents

if __name__ == "__main__":
    load_dotenv()
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    documents = load_law_documents() + load_judgment_documents()

    index = FAISS.from_documents(documents, embeddings)
    index.save_local("data/index")

    print(len(documents))

