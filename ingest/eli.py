import requests
from bs4 import BeautifulSoup

from ai.pdf_reader import readPDF

BASE_URL = "https://api.sejm.gov.pl/eli"


def get_act(eli):
    address = f"{BASE_URL}/acts/{eli}"
    answer = requests.get(address, timeout=30)
    answer.raise_for_status()

    return answer.json()


def get_act_html(eli):
    address = f"{BASE_URL}/acts/{eli}/text.html"
    answer = requests.get(address, timeout=30)
    answer.raise_for_status()

    return answer.text


def html_to_text(html):
    bs = BeautifulSoup(html, "html.parser")
    text = bs.get_text("\n").splitlines()
    clear_text = []
    for line in text:
        if line:
            chopped = line.strip()
            if chopped:
                clear_text.append(chopped)
    return "\n".join(clear_text)


def save_text(text, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def download_pdf(eli, path):
    address = f"{BASE_URL}/acts/{eli}/text.pdf"
    answer = requests.get(address, timeout=60)
    answer.raise_for_status()
    with open(path, "wb") as f:
        f.write(answer.content)


if __name__ == "__main__":
    act = get_act("DU/2023/725")

    html = get_act_html("DU/2023/725")
    text = html_to_text(html)

    save_text(text, "data/law/ustawa_o_ochronie_praw_lokatorow.txt")

    download_pdf("DU/2026/795", "data/law/kodeks_cywilny.pdf")
    kc = readPDF("data/law/kodeks_cywilny.pdf")

    start = kc.find("Art. 659.")
    end = kc.find("Art. 693.")
    if start == -1 or end == -1:
        raise ValueError("Błąd wycinania Kodeksu Cywilnego")
    art = kc[start:end]
    save_text(art, "data/law/kc_najem.txt")

    start2 = kc.find("Art. 385[1].")
    end2 = kc.find("Art. 386.")
    if start2 == -1 or end2 == -1:
        raise ValueError("Błąd wycinania Kodeksu Cywilnego (klauzule)")
    art2 = kc[start2:end2]
    save_text(art2, "data/law/kc_klauzule.txt")
