from langchain_core.tools import tool

# While creting tool, not mandatory but recommended to use doc string and type hints

@tool
def multiply(a:int, b:int)->int:
    """multiplication of two numbers"""
    return a*b

result = multiply.invoke({"a":3,"b":4})

print(result)

print(multiply.name)
print(multiply.description)
print(multiply.args)

print(multiply.args_schema.model_json_schema)

# Second way to create tool using StructuredTool

