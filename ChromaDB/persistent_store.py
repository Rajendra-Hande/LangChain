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

vector_store = Chroma(
    collection_name="sample",
    embedding_function=embeddings,
    persist_directory="./MyChroma_DB"
)

documents = [
    Document(page_content="Python is a programming language.", metadata={"source": "python"}),
    Document(page_content="LangChain is used to build LLM applications.", metadata={"source": "langchain"}),
    Document(page_content="RAG combines retrieval with text generation.", metadata={"source": "rag"})
]

vector_store.add_documents(
    documents=documents
)

print(f"Total Records added : {vector_store._collection.count()}")

records = vector_store.get()

print(records)

results = vector_store.similarity_search(
    query = "Explain python",
    k=3,    
)

for index,doc in enumerate(results,start=1):
    print(f" first {index} document is : {doc.page_content}")

