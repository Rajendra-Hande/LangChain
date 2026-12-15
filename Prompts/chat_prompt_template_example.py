from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv
import os
load_dotenv()

template = ChatPromptTemplate.from_messages(
   [
    (
        'system',
        """
        you are a {topic} expert
        your job is provide explanation in 2 simple lines
        use {level} examples
        """
    ),
    (
        'human',
        """
        explain {topic} in {language}
        """
    )
   ]
)
topic = input("enter topic: ")
level = input("enter level: ")
language = input("enter language: ")

prompt = template.invoke(
    {
        "topic": topic,
        "level": level,
        "language":language
    }
)

for message in prompt.messages:
    print(type(message).__name__,":", message.content)

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

response = llm.invoke(prompt)
print(response.content)



