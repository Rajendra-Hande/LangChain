from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

template = PromptTemplate.from_template("Explain {topic} in simple language")

prompt = template.invoke({"topic":"Python"})

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

response = llm.invoke(prompt)

parser = StrOutputParser()

output = parser.invoke(response)

print(output)


