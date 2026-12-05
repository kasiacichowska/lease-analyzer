from pydantic import BaseModel, Field
from typing import Literal
from datetime import date

class Section(BaseModel):
    number: str = Field(description="Number of section")
    content: str = Field(description="The content of the section")
    category: str | None = Field(default = None, description="Category of the section, can be empty")

class TerminationRight(BaseModel):
    party: Literal["Wynajmujący","Najemca"] = Field(description="The party to whom the right of termination applies.")
    notice_period: int | None = Field(default=None, description="Notice period of the lease, in months. Null if the contract does not mention it.")
    circumstances: str | None = Field(default=None, description="Circumstances that must be met for the termination of the contract.")

class ContractData(BaseModel):
    rent: float = Field(description="Rent for month, in PLN")
    deposit: float | None = Field(default = None, description="Security deposit for owner, in PLN. Null if the contract does not mention it.")
    termination_rights: list[TerminationRight] = Field(default_factory=list, description="Set of rules regarding contract termination")
    sections : list[Section] = Field(description="Sections of the contract")
    kind: Literal["na czas określony","na czas nieokreślony"] = Field(description="Specifies whether the duration of the contract is known.")
    start_date: date = Field(description="When the contract becomes binding")
    end_date: date | None = Field(default=None, description="When the contract stops being binding. Null for contracts of indefinite duration")