from langchain_core.prompts import PromptTemplate


prompt_template = PromptTemplate.from_template("explain {topic} in simple english")

print(type(prompt_template)) #<class 'langchain_core.prompts.prompt.PromptTemplate'>

prompt = prompt_template.invoke(
    {
        "topic":"Python"
    }
)

print(prompt) # text='explain Python in simple english'
print(type(prompt)) # <class 'langchain_core.prompt_values.StringPromptValue'>

print(prompt.text) # explain Python in simple english
# OR
print(prompt.to_string()) # explain Python in simple english