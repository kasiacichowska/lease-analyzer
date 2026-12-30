import json
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class Section(BaseModel):
    number: str = Field(description="Number of section")
    content: str = Field(description="The content of the section")
    category: str | None = Field(
        default=None, description="Category of the section, can be empty"
    )


class TerminationRight(BaseModel):
    party: Literal["Wynajmujący", "Najemca"] = Field(
        description="The party to whom the right of termination applies."
    )
    notice_period: int | None = Field(
        default=None,
        description="Notice period of the lease, in months. Null if the contract does not mention it.",
    )
    circumstances: str | None = Field(
        default=None,
        description="Circumstances that must be met for the termination of the contract.",
    )


class ContractData(BaseModel):
    rent: float = Field(description="Rent for month, in PLN")
    deposit: float | None = Field(
        default=None,
        description="Security deposit for owner, in PLN. Null if the contract does not mention it.",
    )
    termination_rights: list[TerminationRight] = Field(
        default_factory=list, description="Set of rules regarding contract termination"
    )
    sections: list[Section] = Field(description="Sections of the contract")
    kind: Literal["na czas określony", "na czas nieokreślony"] = Field(
        description="Specifies whether the duration of the contract is known."
    )
    start_date: date = Field(description="When the contract becomes binding")
    end_date: date | None = Field(
        default=None,
        description="When the contract stops being binding. Null for contracts of indefinite duration",
    )


class Judgment(BaseModel):
    court: str = Field(description="Name of court, e.g. 'Sąd Rejonowy w Gdyni'")
    case_number: str = Field(description="Number of the judgmnet, e.g. 'I C 543/23'")
    date: str = Field(description="Date of decision in judgments, e.g. '2026-04-25")


class Finding(BaseModel):
    topic: str = Field(description="The main subject of the Finding")
    assessment: Literal["ok", "uwaga", "ryzyko"] = Field(
        description="The evaluation of the Finding. 'ok' is for clause which is complete and fair, 'uwaga' if something is missing or unclear, 'ryzyko' is for clause which is unfavourable or against the law"
    )
    explanation: str = Field(
        description="Description for the tenant in simple Polish. It contains what contract says, what the law says and what does it mean for tenant."
    )
    contract_clause: str | None = Field(
        default=None,
        description="Paragraph of the contract this finding is about. E.g. '§ 6'. Null for situation if something is missing from the contract.",
    )
    legal_basis: list[str] = Field(
        default_factory=list,
        description="Law articles returned from find_law tool, structure: source, article. For example 'Ustawa o ochronie praw lokatorów, Art.6' Never from memory. Empty if no article was found",
    )
    judgments: list[Judgment] = Field(
        default_factory=list,
        description="Court judgments returned by find_judgments tool, structure: court, case number, date. Never from memory. Empty if none were used.",
    )

    @field_validator("judgments", mode="before")
    @classmethod
    def parse_judgment_strings(cls, value):
        return [json.loads(j) if isinstance(j, str) else j for j in value]


class AgentReport(BaseModel):
    agent: str = Field(
        description="Name of the agent that wrote this report, e.g. 'Finanse'"
    )
    findings: list[Finding] = Field(
        description="List of findings about the contract, one finding per issue"
    )


class VerifiedReports(BaseModel):
    reports: list[AgentReport] = Field(
        description="All corrected reports, one per specialist agent."
    )
