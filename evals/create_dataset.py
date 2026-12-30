from dotenv import load_dotenv
from langsmith import Client

from ai.pdf_reader import readPDF

load_dotenv()
client = Client()

DATASET = "lease-analyzer-v2"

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
                    "ok_clauses": ["§ 11"],
                    "risk_clauses": [],
                },
            },
            {
                "inputs": {"contract_text": readPDF("data/eval/umowa_firma.pdf")},
                "outputs": {
                    "forbidden_articles": ["19o"],
                    "ok_clauses": ["§ 10"],
                    "risk_clauses": ["§ 5", "§ 6", "§ 8", "§ 9"],
                },
            },
            {
                "inputs": {"contract_text": readPDF("data/eval/umowa_uczciwa.pdf")},
                "outputs": {
                    "forbidden_articles": ["385[", "19o"],
                    "ok_clauses": ["§ 5", "§ 6", "§ 8", "§ 9", "§ 10"],
                    "risk_clauses": [],
                },
            },
            {
                "inputs": {"contract_text": readPDF("data/eval/umowa_okazjonalna.pdf")},
                "outputs": {
                    "forbidden_articles": ["385[", "19o"],
                    "ok_clauses": ["§ 6", "§ 9"],
                    "risk_clauses": ["§ 5", "§ 8"],
                },
            },
        ],
    )
