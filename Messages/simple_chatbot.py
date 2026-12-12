from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
system_message = SystemMessage(content="You are a helpful assistant.")
messages =[system_message]
while True:
    input_text = input("You: ")
    if input_text.lower() == "exit":
        break    
    human_message = HumanMessage(content=input_text)   
    messages.append(human_message) 
    ai_message = llm.invoke(messages)
    print(f"Assistant: {ai_message.content}")
    messages.append(ai_message)