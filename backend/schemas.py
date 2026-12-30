from pydantic import BaseModel, Field

from ai.schemas import AgentReport


class AnalysisResponse(BaseModel):
    summary: str = Field(description="Final summary of the contract analysis")
    reports: list[AgentReport] = Field(
        description="Reports from the four specialist agents"
    )
