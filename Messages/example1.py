from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
import os

load_dotenv()


llm = ChatOpenAI(
    model="openai/gpt-4o-mini", 
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

system_message = SystemMessage(content="You are a helpful assistant.")
human_message = HumanMessage(content="What is python?")

ai_message = llm.invoke([system_message, human_message])

print(ai_message)
print(ai_message.content)

