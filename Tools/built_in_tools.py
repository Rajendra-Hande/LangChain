from langchain_community.tools import DuckDuckGoSearchRun, ShellTool
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper

wrapper = DuckDuckGoSearchAPIWrapper(
    region="in-en",
    max_results=5
)

search_tool = DuckDuckGoSearchRun(
    api_wrapper=wrapper
)

result = search_tool.invoke("what is weather toady in hyderabad")

print(result)

shell_tool = ShellTool()

result1 = shell_tool.invoke('dir')

print (result1)


