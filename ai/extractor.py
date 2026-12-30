from ai.llm import get_model
from ai.prompts.extraction import extraction_prompt
from ai.schemas import ContractData


def extract_contract_data(text):
    chain = extraction_prompt | get_model().with_structured_output(
        ContractData, include_raw=True
    )

    return chain.invoke({"contract_text": text})
