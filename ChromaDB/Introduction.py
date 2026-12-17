from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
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





