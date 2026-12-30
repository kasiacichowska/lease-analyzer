from dotenv import load_dotenv
from langsmith import Client

from agents.graph import build_graph

load_dotenv()
client = Client()
graph = build_graph()


def target(inputs: dict) -> dict:
    result = graph.invoke({"contract_text": inputs["contract_text"]})

    reports = []
    for report in result["reports"]:
        reports.append(report.model_dump())

    verified_reports = []
    for report in result["verified_reports"]:
        verified_reports.append(report.model_dump())

    return {
        "summary": result["summary"],
        "reports": reports,
        "verified_reports": verified_reports,
    }


def all_legal_basis(reports):
    basis = []
    for report in reports:
        for finding in report["findings"]:
            basis.extend(finding["legal_basis"])
    return basis


def verified_no_forbidden_articles(outputs: dict, reference_outputs: dict) -> bool:
    for article in all_legal_basis(outputs["verified_reports"]):
        for forbidden in reference_outputs["forbidden_articles"]:
            if forbidden in article:
                return False
    return True


def raw_no_forbidden_articles(outputs: dict, reference_outputs: dict) -> bool:
    for article in all_legal_basis(outputs["reports"]):
        for forbidden in reference_outputs["forbidden_articles"]:
            if forbidden in article:
                return False
    return True


def clause_not_risk(outputs: dict, reference_outputs: dict) -> bool:
    for report in outputs["verified_reports"]:
        for finding in report["findings"]:
            if (
                finding["contract_clause"] is not None
                and reference_outputs["clause_not_risk"] in finding["contract_clause"]
                and finding["assessment"] == "ryzyko"
            ):
                return False
    return True


def summary_has_sections(outputs):
    return (
        ("Najważniejsze ryzyka" in outputs["summary"])
        and ("Na co uważać" in outputs["summary"])
        and ("Co jest w porządku" in outputs["summary"])
    )


client.evaluate(
    target,
    data="lease-analyzer",
    evaluators=[
        verified_no_forbidden_articles,
        raw_no_forbidden_articles,
        clause_not_risk,
        summary_has_sections,
    ],
    experiment_prefix="verifier-v2",
    num_repetitions=3,
    max_concurrency=3,
)
