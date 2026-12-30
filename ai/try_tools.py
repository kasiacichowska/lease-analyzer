from ai.llm import get_model
from ai.tools import find_judgments, find_law

model = get_model().bind_tools([find_law, find_judgments])
response = model.invoke("Kiedy wynajmujący musi zwrócić kaucję najemcy?")
print(response.tool_calls)
