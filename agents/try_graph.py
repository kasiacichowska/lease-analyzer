from agents.graph import build_graph
from ai.pdf_reader import readPDF

agreement = readPDF("data/umowa.pdf")
graph = build_graph()

result = graph.invoke({"contract_text": agreement})

print("PRZED:")
for report in result["reports"]:
    print(report.agent, len(report.findings))

print("PO:")
for report in result["verified_reports"]:
    print(report.agent, len(report.findings))

print(result["summary"])
