from langchain_core.tools import tool, StructuredTool,BaseTool
from pydantic import BaseModel, Field
from typing import Type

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

class MultiplyInput(BaseModel):
    a:int = Field(required=True, description="First number" )
    b:int = Field(required=True, description="Second number" )


def multiply(a:int,b:int)->int:    
    return a*b

multiply_tool = StructuredTool.from_function(
    func=multiply,
    name="multiply",
    description="Multiplication of two numbers",
    args_schema=MultiplyInput
)

result1 = multiply_tool.invoke({"a":4,"b":5})

print("-----------------------------------------")
print(result1)

print(multiply_tool.name)
print(multiply_tool.description)
print(multiply_tool.args)

print(multiply_tool.args_schema.model_json_schema)


# Third way to create tool using BaseTool

class MultiplyTool(BaseTool):
    name : str = "multiply",
    description : str = "Multiplication of two numbers"
    args_schema : Type[BaseModel] = MultiplyInput

    def _run(self, a : int, b : int)->int:
        return a*b

multiply_tool2 = MultiplyTool()

result2 = multiply_tool2.invoke({"a":5,"b":6})

print("-----------------------------------------")
print(result2)

print(multiply_tool2.name)
print(multiply_tool2.description)
print(multiply_tool2.args)
