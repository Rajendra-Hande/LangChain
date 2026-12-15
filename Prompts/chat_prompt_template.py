from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv
import os
load_dotenv()

# template = ChatPromptTemplate.from_messages(
#    [
#     SystemMessage("you are a python expert"),
#     HumanMessage("explain lists")
#    ]
# )

template = ChatPromptTemplate.from_messages(
   [
    ('system',"you are a python expert"),
    ('human',"explain lists")
   ]
)

prompt = template.invoke({})

for message in prompt.messages:
    print(type(message).__name__,":", message.content)

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

response = llm.invoke(prompt)
print(response.content)



