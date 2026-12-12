from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

system_message = SystemMessage(content="You are a helpful assistant.")
human_message = HumanMessage(content="What is the capital of France?")
ai_message = AIMessage(content="The capital of France is Paris.")

# print the entire system message object
print(system_message) 
# Response: content='You are a helpful assistant.' additional_kwargs={} response_metadata={}

# only print the content of the system message
print(system_message.content)

# print the entire human message object
print(human_message)
#Response : content='What is the capital of France?' additional_kwargs={} response_metadata={}

# only print the content of the human message
print(human_message.content)

# print the entire AI message object
print(ai_message)
# Response : content='The capital of France is Paris.' additional_kwargs={} 
             #response_metadata={} tool_calls=[] invalid_tool_calls=[]
# only print the content of the AI message
print(ai_message.content)
