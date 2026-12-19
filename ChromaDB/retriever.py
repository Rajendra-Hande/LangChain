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
    Document(page_content="Python is widely used for machine learning and artificial intelligence.", metadata={"id": 1}),
    Document(page_content="Python is a popular language for building AI applications.", metadata={"id": 2}),
    Document(page_content="Machine learning helps computers learn patterns from data.", metadata={"id": 3}),
    Document(page_content="Cricket is a popular sport played between two teams.", metadata={"id": 4}),
    Document(page_content="Eating fruits and vegetables supports a healthy diet.", metadata={"id": 5})
]

vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings  
)

retriever = vector_store.as_retriever(
    search_type = "similarity",
    search_kwargs = {"k":2}
)

result = retriever.invoke("what is python")

for index, doc in enumerate(result,start=1):
    print(doc.page_content)
