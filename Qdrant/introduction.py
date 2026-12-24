# pip install qdrant-client
from qdrant_client import QdrantClient, models
from dotenv import load_dotenv

load_dotenv()
import os

# using Docker i have setup locally
# docker pull qdrant/qdrant
# docker run -d --name qdrant `
#   -p 127.0.0.1:6333:6333 `
#   -p 127.0.0.1:6334:6334 `
#   -v qdrant_storage:/qdrant/storage `
#   qdrant/qdrant

# Open your browser:
# http://localhost:6333/dashboard

#client = QdrantClient(url="http://localhost:6333") 
#print(client.get_collections())

#Cloude setup
client = QdrantClient(
    url = "https://a077b55f-0827-497d-83b4-df27bbe56854.us-east-1-1.aws.cloud.qdrant.io",
    api_key=os.getenv("QDRANT_API_KEY"))

print(client.get_collections())