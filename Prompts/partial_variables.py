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

prompt_template = PromptTemplate.from_template(
    "explain {topic} at {level} level",
    partial_variables={
        "topic":"Python",
        "level":"beginner"
    }
    )
prompt = prompt_template.invoke(
    {
        # "topic":"Java",
        # "level":"Advance"
    }
)
print(prompt)

#Without using prompt template we can create dynamic prompt by using 
#string concatination
# Example:
# "explain "+topic+ "at "+level+ "level"
# OR
# Using formated string
# Example:
# f"explain {python} at {beginner} level"

response = llm.invoke(prompt)
print(response.content)