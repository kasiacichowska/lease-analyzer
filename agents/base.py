from langchain.agents import create_agent
from ai.llm import get_model
from ai.tools import find_law, find_judgments
from ai.schemas import AgentReport

def run_agent(system_prompt, contract_text):
    agent = create_agent(model=get_model(),tools=[find_law, find_judgments],system_prompt=system_prompt,response_format=AgentReport)
    result = agent.invoke({"messages":[{"role":"user", "content":f"Rental agreement:\n\n{contract_text}"}]})

    return result