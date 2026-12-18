from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

from dotenv import load_dotenv
import os

load_dotenv()

embeddings = OpenAIEmbeddings(
    model="openai/text-embedding-3-small",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    check_embedding_ctx_length=False
)

# vector_store = Chroma(
#     embedding_function=embeddings,
#     persist_directory= "./MyChroma_DB"
# )

# create three text in a list texts
texts = [
    "The quick brown fox jumps over the lazy dog.",
    "LangChain makes it easier to build applications with LLMs.",
    "Chroma is a vector database for AI applications."
    ]

vector_store = Chroma.from_texts(
    texts = texts,
    embedding= embeddings,
    collection_name="First_store"
)

records = vector_store.get()
print(records)
print(f"collection name: {vector_store._collection.name}")
print(f"\nTotal documents: {records["ids"]}")
print(f"\nDocuments : {records["documents"]}")

# Hanling documents
documents = [
    Document(
        page_content="Python is a popular programming language used for AI, machine learning, and web development.",
        metadata={
            "id": 1,
            "title": "Introduction to Python",
            "source": "python_guide.pdf",
            "category": "Programming",
            "author": "Rajendra",
            "year": 2026
        }
    ),

    Document(
        page_content="LangChain is a framework for building applications using large language models (LLMs).",
        metadata={
            "id": 2,
            "title": "Introduction to LangChain",
            "source": "langchain_tutorial.pdf",
            "category": "Artificial Intelligence",
            "author": "Rajendra",
            "year": 2026
        }
    ),

    Document(
        page_content="Retrieval-Augmented Generation (RAG) combines information retrieval with LLMs to generate context-aware responses.",
        metadata={
            "id": 3,
            "title": "Understanding RAG",
            "source": "rag_documentation.pdf",
            "category": "Artificial Intelligence",
            "author": "Rajendra",
            "year": 2026
        }
    )
]

vectors = Chroma.from_documents(
    documents= documents,
    embedding= embeddings,
    collection_name="second_store"
)

print(vectors)
print(vectors._collection.name)

records = vectors.get()
print(len(records["ids"]))

for doc,metadata in zip(records["documents"], records["metadatas"]):
    print(f"documnets :{doc}")
    print(f"metadatas : {metadata}")

 





