from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv
import os

load_dotenv()

prompt1 = PromptTemplate(
    template="Generate detailed report on {topic}",
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template="Generate 5 pointer summary of following \n {text}",
    input_variables=['text']
)


model = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
) 

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({"topic":"COVID"})

print(result)

# Alternate way of sequential chain
chain1 = RunnableSequence(
    prompt1, model, parser
)

result1 = chain1.invoke({"topic":"COVID"})

print(result1)







