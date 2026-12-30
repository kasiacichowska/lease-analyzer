from langchain_core.prompts import ChatPromptTemplate

extraction_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """Take informations only from the contract. Don't guess. Give amounts in PLN, without "zł" and spaces. If agreement doesn't say something - don't guess, return null.""",
        ),
        ("human", "Rental agreement:\n\n{contract_text}"),
    ]
)
