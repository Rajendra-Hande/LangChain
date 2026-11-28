from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv('OPENROUTER_APIKEY'),
    )

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": "What is the capital of India?"}
    ]
)
print(response.choices[0].message.content)