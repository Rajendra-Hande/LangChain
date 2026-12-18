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
    Document(page_content="Python is a programming language.", metadata={"source": "python"}),
    Document(page_content="LangChain is used to build LLM applications.", metadata={"source": "langchain"}),
    Document(page_content="RAG combines retrieval with text generation.", metadata={"source": "rag"})
]

ids=["101","102","103"]

vetors = Chroma.from_documents(
    documents = documents,
    embedding= embeddings,
    ids= ids,
    collection_name="sample_store"
    )

record = vetors.get(ids=["101"])

print(record["ids"])
print(record["documents"])
print(record["metadatas"])

record = vetors.get(ids=["101"],include=["documents","metadatas","embeddings"])

print(record["ids"])
print(record["documents"])
print(record["metadatas"])
print(record["embeddings"])


