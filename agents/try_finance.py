from agents.base import run_agent
from agents.prompts import FINANCE_PROMPT
from ai.pdf_reader import readPDF

agreement = readPDF("data/umowa.pdf")
result = run_agent(FINANCE_PROMPT, agreement)

for mess in result["messages"]:
    calls = getattr(mess, "tool_calls", None)
    if calls:
        for call in calls:
            print(call["name"], call["args"])

print(result["structured_response"].model_dump())
