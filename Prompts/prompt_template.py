from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

import os

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

prompt_template = PromptTemplate.from_template("explain {topic} in simple english")

# prompt_template = PromptTemplate.from_template(
# '''explain {topic} to a beginer
# use:
# -simple english
# -5 bullet point
# -One real life example
# '''
# )


print(type(prompt_template)) #<class 'langchain_core.prompts.prompt.PromptTemplate'>

input_text = input("enter topic:")
prompt = prompt_template.invoke(
    {
        "topic":input_text
    }
)

print(prompt) # text='explain Python in simple english'
print(type(prompt)) # <class 'langchain_core.prompt_values.StringPromptValue'>

print(prompt.text) # explain Python in simple english
# OR
print(prompt.to_string()) # explain Python in simple english

response = llm.invoke(prompt)

print(response.content)