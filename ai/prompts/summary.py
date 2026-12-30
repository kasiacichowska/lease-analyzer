from langchain_core.prompts import ChatPromptTemplate

summary_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are an agent who analyzes rental agreements and identifies the five most important points for the tenant. Respond in Polish, based solely on the text of the agreement. If any information is missing, write "brak informacji".""",
        ),
        ("human", "Rental agreement:\n\n{contract_text}"),
    ]
)
