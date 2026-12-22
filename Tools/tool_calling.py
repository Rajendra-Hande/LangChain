from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage 
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# Tool creation
@tool
def multiply(a:int,b:int)->int:
    """Multiplication of two integer numbers"""
    return a*b

#Tool Binding
llm_with_tool = llm.bind_tools([multiply])

#Tool calling
'''
# invoking llm for other than multiplication
response = llm_with_tool.invoke("what is the capital of india") 

print(response.content) # you get content but tool_calls list is empty

response1 = llm_with_tool.invoke("can you multiply 2 and 4") 

print(response1) # content empty but tool_calls have one object

#tool execution
result = multiply.invoke(response1.tool_calls[0])
print(result) # content='8' name='multiply' tool_call_id='call_xw1qEYkH6rvUQdyhnZJZwuEA', it is a ToolMessage

result = multiply.invoke(response1.tool_calls[0]['args']) # 8
print(result)
'''
# Basically what we want to do is

quary = HumanMessage('Can you multiply 3 and 5')
messages = [quary]

#Tool calling
result = llm_with_tool.invoke(messages) 

messages.append(result)

#tool execution
tool_result = multiply.invoke(result.tool_calls[0])

messages.append(tool_result)

final_result = llm_with_tool.invoke(messages) 
print(final_result.content)





