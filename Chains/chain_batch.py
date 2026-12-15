from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

prompt = ChatPromptTemplate.from_template("Explain {topic} in simple language in 2 lines")

model = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

parser = StrOutputParser()

chain = prompt | model | parser

responses = chain.batch(
    [
        {"topic": "python"},
        {"topic": "Langchain"},
        {"topic": "RAG"}
    ]
)

print(responses)

#or

for response in responses:
    print(response)
    print()






