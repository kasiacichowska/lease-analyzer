import json
import operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from agents.base import run_agent
from agents.prompts import FINANCE_PROMPT, TERMINATION_PROMPT, FINAL_PROMPT, REPAIRS_PROMPT, CLAUSES_PROMPT
from ai.llm import get_model
from ai.schemas import AgentReport

class GraphState(TypedDict):
    contract_text: str
    reports: Annotated[list[AgentReport],operator.add]
    summary: str

def finance_node(state):
    result = run_agent(FINANCE_PROMPT, state["contract_text"])
    return {"reports":[result["structured_response"]]}

def termination_node(state):
    result = run_agent(TERMINATION_PROMPT, state["contract_text"])
    return {"reports":[result["structured_response"]]}

def repairs_node(state):
    result = run_agent(REPAIRS_PROMPT, state["contract_text"])
    return {"reports":[result["structured_response"]]}

def clauses_node(state):
    result = run_agent(CLAUSES_PROMPT, state["contract_text"])
    return {"reports":[result["structured_response"]]}

def final_node(state):
    reports_json = json.dumps([r.model_dump() for r in state["reports"]], ensure_ascii=False, indent=2)
    prompt = ChatPromptTemplate.from_messages([("system", FINAL_PROMPT),("user","{reports}")])
    chain = prompt | get_model() | StrOutputParser()
    return {"summary": chain.invoke({"reports":reports_json})}

def build_graph():
    graph = StateGraph(GraphState)

    graph.add_node("finance",finance_node)
    graph.add_node("termination", termination_node)
    graph.add_node("repairs", repairs_node)
    graph.add_node("clauses", clauses_node)
    graph.add_node("final", final_node)

    graph.add_edge(START, "finance")
    graph.add_edge(START, "termination")
    graph.add_edge(START, "repairs")
    graph.add_edge(START, "clauses")
    graph.add_edge("finance","final")
    graph.add_edge("termination","final")
    graph.add_edge("repairs","final")
    graph.add_edge("clauses","final")
    graph.add_edge("final",END)

    
    
    return graph.compile()