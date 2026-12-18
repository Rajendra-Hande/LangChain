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

documents = [
    Document(page_content="Python is widely used for machine learning and artificial intelligence.", metadata={"id": 1}),
    Document(page_content="Python is a popular language for building AI applications.", metadata={"id": 2}),
    Document(page_content="Machine learning helps computers learn patterns from data.", metadata={"id": 3}),
    Document(page_content="Cricket is a popular sport played between two teams.", metadata={"id": 4}),
    Document(page_content="Eating fruits and vegetables supports a healthy diet.", metadata={"id": 5})
]

vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings, 
    collection_name="sample"
)

question = input("Ask question :")

if not question:
    question = "what is python"

results = vector_store.similarity_search(
    query = question,
    k=2
)

for index,doc in enumerate(results, start=1):
    print("\n",doc.page_content)
    print("\n",doc.metadata)

# Chroma uses Squared euclidean distance, based on score we can check
result = vector_store.similarity_search_with_score(
    query=question,
    k=3
)  
print(result) 

result = vector_store.similarity_search(
    query=question,
    k=3,
    filter={"id":1}
)  
print(f"After filter: {result}") 

result = vector_store.similarity_search(
    query=question,
    k=3,
    where_document={
        "$contains":"Python"
    }
)  
print(f"After filter: {result}") 