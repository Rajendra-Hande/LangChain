from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

embedding = OpenAIEmbeddings(
    model="text-embedding-3-large",
    dimensions=32,
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv('OPENROUTER_APIKEY')
)

# embedding = OpenAIEmbeddings(model="text-embedding-3-large",dimensions=32)

result = embedding.embed_query("Delhi is the capital of India")

print(str(result))