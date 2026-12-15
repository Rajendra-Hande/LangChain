from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

prompt = PromptTemplate.from_template("Explain {topic} in simple language")

model = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

parser = StrOutputParser()

chain = prompt | model | parser

query = input("enter the question:")

respose = chain.invoke({
    "topic": query    
})

print(respose)

chain.get_graph().print_ascii()





