import time
from datetime import date

from langchain_core.output_parsers import StrOutputParser

from ai.extractor import extract_contract_data
from ai.llm import get_model
from ai.pdf_reader import readPDF
from ai.prompts.summary import summary_prompt
from ai.schemas import ContractData, Section, TerminationRight

pdf = readPDF("data/umowa.pdf")

chain = summary_prompt | get_model() | StrOutputParser()

summary = chain.invoke({"contract_text": pdf})

print(summary)

start = time.perf_counter()
result = extract_contract_data(pdf)
end = time.perf_counter()
duration_time = end - start

print("ai: ", result["parsed"].model_dump())
print("czas ai: ", duration_time)
print("liczba tokenow: ", result["raw"].usage_metadata)

section1 = Section(
    number="§1",
    content="1. Wynajmujący oświadcza, że jest właścicielem lokalu mieszkalnego położonego w Warszawie przy ul. Przykładowej 15, nr lokalu 7, zwanego dalej lokalem mieszkalnym. 2. Lokal mieszkalny składa się z 2 pokoi oraz przedpokoju, kuchni, łazienki z toaletą, balkonu oraz piwnicy. 3. Powierzchnia użytkowa lokalu mieszkalnego, o którym mowa w pkt 1, wynosi 48,50 m². Lokal jest objęty wpisem do księgi wieczystej o numerze WA0X/00000000/0 (zwanym dalej „wpisem do KW”) prowadzonej przez Sąd Rejonowy w Warszawie. 4. Zgodnie z wpisem do KW piwnica ma charakter pomieszczenia przynależnego, opłaty zaś będą doliczane do czynszu zgodnie z regulaminem rozliczania kosztów gospodarowania zasobami mieszkaniowymi oraz ustalania opłat za użytkowanie lokali Spółdzielni Mieszkaniowej „Przykład”.",
    category="Dane nieruchomości",
)
section2 = Section(
    number="§2",
    content="1. Wynajmujący oddaje Najemcy do używania ww. lokal mieszkalny wraz z wyposażeniem (lista przedmiotów zostaje załączona do niniejszej umowy w formie załącznika). 2. Najemca oświadcza, że zobowiązuje się płacić Wynajmującemu ustalony czynsz.",
    category="Przedmiot najmu",
)


termination_right1 = TerminationRight(
    party="Wynajmujący",
    notice_period=1,
    circumstances="Najemca pomimo pisemnego upomnienia nadal używa lokalu w sposób sprzeczny z umową lub niezgodnie z jego przeznaczeniem, zaniedbuje obowiązki, dopuszczając do powstawania szkód, niszczy urządzenia przeznaczone do wspólnego korzystania przez mieszkańców albo wykracza w sposób rażący lub uporczywy przeciwko porządkowi domowemu, czyniąc uciążliwym korzystanie z innych lokali.",
)
termination_right2 = TerminationRight(
    party="Wynajmujący",
    notice_period=1,
    circumstances="Najemca, pomimo pisemnego uprzedzenia o zamiarze wypowiedzenia umowy najmu i wyznaczenia dodatkowego terminu spłaty, zalega z płatnościami czynszu za przynajmniej 3 pełne okresy.",
)
termination_right3 = TerminationRight(
    party="Wynajmujący",
    notice_period=1,
    circumstances="Najemca wynajął, podnajął albo oddał do bezpłatnego użytku lokal mieszkalny lub jego część osobom trzecim bez zgody Wynajmującego.",
)

contract_data = ContractData(
    rent=3200.00,
    deposit=4500.00,
    termination_rights=[termination_right1, termination_right2, termination_right3],
    sections=[section1, section2],
    kind="na czas określony",
    start_date=date(2027, 1, 1),
    end_date=date(2027, 12, 31),
)
print("moje: ", contract_data)
