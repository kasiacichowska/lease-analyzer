# Lease Analyzer

Program, który czyta umowę najmu mieszkania (PDF) i sprawdza ją z polskim prawem z perspektywy najemcy. Na końcu podsumowanie po polsku: co jest ryzykiem, na co uważać i co jest w porządku, z podstawą prawną przy każdym punkcie.

Projekt na zaliczenie przedmiotu TEG.

## Jak to działa

```mermaid
flowchart LR
    PDF[Umowa PDF] --> F[Finanse]
    PDF --> T[Wypowiedzenie]
    PDF --> R[Obowiązki i naprawy]
    PDF --> C[Klauzule niedozwolone]
    F --> V[Weryfikator]
    T --> V
    R --> V
    C --> V
    V --> S[Agent końcowy]
    S --> W[Podsumowanie]
```

1. Tekst umowy trafia do 4 agentów, którzy działają równolegle (LangGraph). Każdy zajmuje się jednym tematem.
2. Agenci szukają przepisów i wyroków przez narzędzia `find_law` i `find_judgments` (RAG na FAISS). Każdy zwraca raport w stałym formacie (Pydantic): temat, ocena `ok` / `uwaga` / `ryzyko`, wyjaśnienie, paragraf umowy, podstawa prawna, wyroki.
3. Weryfikator sprawdza raporty: czy porównanie z prawem jest w dobrą stronę, czy przepisy pasują do tematu, czy art. 385¹–385³ KC w ogóle dotyczą tej umowy, usuwa duplikaty i oceny, które przeczą wyjaśnieniu.
4. Agent końcowy pisze jedno podsumowanie dla najemcy.

### Skąd są przepisy i wyroki

- **Ustawa o ochronie praw lokatorów** (tekst jednolity DU/2023/725) i **Kodeks cywilny** (art. 659–692 o najmie i 385¹–385³ o klauzulach niedozwolonych, DU/2026/795) z API Sejmu (ELI)
- **Wyroki sądów rejonowych** w sprawach o najem z API SAOS

Teksty są pocięte na artykuły (120 artykułów) i wyroki na fragmenty, a potem zapisane w indeksie FAISS (embeddingi OpenAI `text-embedding-3-small`).

## Technologie

Python 3.12, uv, LangChain, LangGraph, OpenAI, FAISS, Pydantic, FastAPI, Streamlit, LangSmith, pytest, ruff, pre-commit, GitHub Actions

## Struktura

```
ingest/     pobieranie ustaw (ELI) i wyroków (SAOS)
rag/        cięcie na artykuły, budowa indeksu FAISS, wyszukiwanie
ai/         model, czytanie PDF, schematy Pydantic, narzędzia find_law i find_judgments
agents/     prompty, agenci, graf LangGraph
backend/    FastAPI: GET /health, POST /analyze
frontend/   Streamlit
evals/      ewaluacja w LangSmith
tests/      testy pytest
data/       teksty ustaw, wyroki, przykładowa umowa, umowy do ewaluacji (data/eval)
```

## Uruchomienie

### 1. Instalacja

```
uv sync
```

### 2. Plik `.env`

Skopiuj `.env.example` do `.env` i wpisz swoje klucze:

```
OPENAI_API_KEY=...
OPENAI_MODEL=gpt-5.4-mini
LANGSMITH_API_KEY=...
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://aws.api.smith.langchain.com
```

LangSmith jest potrzebny tylko do ewaluacji i podglądu uruchomień. `LANGSMITH_ENDPOINT` zależy od regionu konta.

### 3. Indeks FAISS (płatne API, raz)

Teksty ustaw i wyroki są już w `data/`, więc wystarczy zbudować indeks:

```
uv run python -m rag.build_index
```

Żeby pobrać dane od nowa: `uv run python -m ingest.eli` i `uv run python -m ingest.saos`, a potem znowu `rag.build_index`.

### 4. Aplikacja

W dwóch terminalach:

```
uv run uvicorn backend.main:app --reload
uv run streamlit run frontend/app.py
```

Strona otworzy się pod `http://localhost:8501`. Wybierasz PDF umowy i klikasz "Analizuj". Analiza trwa około 40 sekund.

Bez frontendu: `http://127.0.0.1:8000/docs` albo `uv run python -m agents.try_graph` (analiza `data/umowa.pdf` w terminalu).

## Testy i jakość kodu

```
uv run pytest
uv run pre-commit run --all-files
```

9 testów (czytanie PDF, cięcie ustaw na artykuły, backend). Testy nie wołają OpenAI, więc nic nie kosztują. Przy każdym PR GitHub Actions uruchamia ruff i pytest.

## Ewaluacja

```
uv run python -m evals.create_dataset
uv run python -m evals.run_eval
```

### Etap 1: jedna umowa, poprawianie weryfikatora

Graf był uruchamiany 3 razy na `data/umowa.pdf` (wynajmujący jest osobą prywatną). Sprawdzałam, czy po weryfikatorze nie ma art. 385¹–385³ KC ani art. 19o (najem instytucjonalny) i czy § 11 (wypowiedzenie dopiero po 3 okresach zaległości, tak jak w ustawie) nie jest oznaczony jako ryzyko.

| evaluator | weryfikator v1 | weryfikator v2 |
|---|---|---|
| `raw_no_forbidden_articles` (przed weryfikatorem) | 0/3 | 0/3 |
| `verified_no_forbidden_articles` | 1/3 | 3/3 |
| `clause_not_risk` | 1/3 | 3/3 |
| `summary_has_sections` | 3/3 | 3/3 |

W v2 do promptu weryfikatora doszły dwie reguły: art. 19o dotyczy najmu instytucjonalnego, a ocena nie może przeczyć wyjaśnieniu. Pierwsza ewaluacja znalazła też błąd: model czasem zwracał wyrok jako tekst zamiast obiektu i cała analiza się wysypywała. Naprawione walidatorem w `ai/schemas.py`.

### Etap 2: cztery umowy

Do `data/eval/` doszły 3 umowy przygotowane specjalnie do testów, z góry wiadomo, co powinno w nich wyjść:

| umowa | co jest w środku | czego oczekuję |
|---|---|---|
| `data/umowa.pdf` | zwykła umowa, wynajmujący prywatny | § 11 nie jako ryzyko |
| `umowa_firma.pdf` | wynajmujący to spółka; kaucja 15x czynsz (max 12x, art. 6), podwyżka SMS-em w każdej chwili (art. 8a), najemca wymienia instalacje i okna (art. 6a), wejście do lokalu bez uprzedzenia (art. 10) | § 5, 6, 8, 9 jako ryzyko; tu art. 385¹ wolno cytować |
| `umowa_uczciwa.pdf` | wszystko zgodne z ustawą | § 5, 6, 8, 9, 10 nie jako ryzyko |
| `umowa_okazjonalna.pdf` | najem okazjonalny; kaucja 8x czynsz (max 6x, art. 19a), najemca płaci za wszystkie naprawy | § 5 i 8 jako ryzyko, § 6 i 9 nie |

Evaluatory:
- `verified_no_forbidden_articles` / `raw_no_forbidden_articles` - zakazane artykuły po / przed weryfikatorem (lista zależy od umowy)
- `risk_clauses_found` - jaka część celowo złych paragrafów dostała ocenę `ryzyko`
- `ok_clauses_not_risk` - czy żaden dobry paragraf nie dostał oceny `ryzyko`
- `summary_has_sections` - czy podsumowanie ma wszystkie sekcje

Wynik (4 umowy x 3 powtórzenia = 12 uruchomień):

| evaluator | wynik |
|---|---|
| `risk_clauses_found` | 6/6 (każde ryzyko znalezione za każdym razem) |
| `verified_no_forbidden_articles` | 12/12 |
| `raw_no_forbidden_articles` (przed weryfikatorem) | 6/12 |
| `ok_clauses_not_risk` | 10/12 |
| `summary_has_sections` | 12/12 |

Uczciwa umowa nie dostała ani jednego ryzyka. Z dwóch błędów `ok_clauses_not_risk` jeden to za surowy evaluator (model słusznie zauważył, że w umowie ze spółką najemca nie może wcześniej wypowiedzieć umowy, i podpiął to pod § 10), a drugi to prawdziwa pomyłka (raz na 3 agent nazwał ustawowe przyczyny wypowiedzenia w § 11 „zbyt szerokimi”).

Jedno uruchomienie trwa około 35 sekund i kosztuje około 0,08 USD.

## Ograniczenia

- Agenci przed weryfikatorem dalej cytują przepisy nie na temat, poprawia to dopiero weryfikator.
- Ewaluacja to 4 umowy (3 napisane do testów) i 3 powtórzenia, to nieduża próba.
- Baza wyroków jest ograniczona (wyroki sądów rejonowych z SAOS).
- Model czasem podaje artykuł Kodeksu zamiast paragrafu umowy albo opisuje ten sam paragraf w dwóch sekcjach.
- Tylko umowy w PDF z warstwą tekstową (bez skanów).

## AI w projekcie

Opis użycia AI jest w [AGENTS_REPORT.md](AGENTS_REPORT.md).
