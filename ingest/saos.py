import json
import time

import requests

from ingest.eli import html_to_text

SAOS_URL = "https://www.saos.org.pl/api"


def search_judgments(phrase):
    address = f"{SAOS_URL}/search/judgments"
    answer = requests.get(
        address,
        params={
            "all": phrase,
            "pageSize": 10,
            "courtType": "COMMON",
            "ccCourtType": "DISTRICT",
            "sortingField": "JUDGMENT_DATE",
            "sortingDirection": "DESC",
        },
        timeout=30,
    )
    answer.raise_for_status()
    return answer.json()["items"]


def get_judgment(judgment_id):
    address = f"{SAOS_URL}/judgments/{judgment_id}"
    answer = requests.get(address, timeout=30)
    answer.raise_for_status()
    return answer.json()["data"]


def to_record(judgment):
    return {
        "id": judgment["id"],
        "case_number": judgment["courtCases"][0]["caseNumber"],
        "date": judgment["judgmentDate"],
        "court": judgment["division"]["court"]["name"],
        "text": html_to_text(judgment["textContent"]),
    }


if __name__ == "__main__":
    phrases = [
        "zwrot kaucji najem lokalu",
        "wypowiedzenie umowy najmu na czas określony",
        "podnajem lokalu bez zgody",
        "drobne naprawy najemca",
    ]

    for phrase in phrases:
        results = search_judgments(phrase)
        for result in results:
            judgment = get_judgment(result["id"])
            record = to_record(judgment)
            with open(
                f"data/judgments/{record['id']}.json", "w", encoding="utf-8"
            ) as f:
                json.dump(record, f, ensure_ascii=False, indent=2)
            print(record["case_number"])
            time.sleep(0.5)
