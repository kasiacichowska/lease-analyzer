from dotenv import load_dotenv
from langsmith import Client

from ai.pdf_reader import readPDF

load_dotenv()
client = Client()

DATASET = "lease-analyzer"

if not client.has_dataset(dataset_name=DATASET):
    dataset = client.create_dataset(
        DATASET, description="Rental agreement with expected checks"
    )
    client.create_examples(
        dataset_id=dataset.id,
        examples=[
            {
                "inputs": {"contract_text": readPDF("data/umowa.pdf")},
                "outputs": {
                    "forbidden_articles": ["385[", "19o"],
                    "clause_not_risk": "§ 11",
                },
            }
        ],
    )
