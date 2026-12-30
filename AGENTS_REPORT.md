# Raport - AI w projekcie

## Jakie narzędzia

- Claude (Anthropic) w projekcie na claude.ai - jedyne narzędzie AI, którego używałam

## Do czego

- Lekcje - teoria krok po kroku przed każdą częścią projektu (API, RAG, agenty, LangGraph)
- Architektura - Claude zaproponował, jakie foldery i pliki zrobić (sama struktura, bez kodu w środku)
- Sprawdzanie mojego kodu i szukanie błędów w tracebackach
- Prompty - najpierw sama napisałam `FINANCE_PROMPT`, Claude uporządkował go w sekcje, a potem na jego podstawie napisał na moją prośbę `TERMINATION_PROMPT`, `REPAIRS_PROMPT`, `CLAUSES_PROMPT`, `FINAL_PROMPT` i `VERIFIER_PROMPT` (razem z dwiema regułami dodanymi po ewaluacji)
- Gotowe do wklejenia, z wyjaśnieniem każdej linijki: konfiguracja pre-commit i GitHub Actions, `evals/create_dataset.py`, walidator wyroków w `ai/schemas.py`, część evaluatorów i funkcja pomocnicza `clause_assessments`
- README - napisał Claude na podstawie mojego repo i wyników ewaluacji, ja sprawdziłam i poprawiłam
- Szkice opisów PR
- Nazwy gałęzi i commitów
- 3 umowy testowe w `data/eval/` (PDF) i oczekiwane wyniki do ewaluacji - wygenerował Claude, ja sprawdziłam
- Ten raport - napisał go Claude, ja dałam treść (czego używałam, co działało, co poprawiałam) i poprawiłam w odpowiednich miejscach

## Jak skonfigurowałam

- Claude nie pisze kodu aplikacji, tylko tłumaczy, podpowiada (na prośbę) i sprawdza
- Repo tylko do odczytu, bez `.env`, bez uruchamiania kodu (wyniki wklejałam ja, jeżeli miałam wątpliwości lub pojawiał się błąd)

## Co zadziałało

- Znajdowanie błędów w moim kodzie - literówka `ai.scehmas` w imporcie, zły nawias w `return` węzła grafu, `UnboundLocalError` przez nadpisaną zmienną
- SAOS zwracał 400 - okazało się, że `DISTRICT` trzeba podać w `ccCourtType`
- `DU/2025/413` to ustawa zmieniająca, tekst jednolity to `DU/2023/725`
- Klasa `Judgment`, kiedy model zwracał wyroki w złym formacie (`ValidationError`)

## Co nie zadziałało

- Podpowiedź do numeru artykułu w metadanych dawała tylko "Art." - poprawiona
- Model OpenAI mimo promptów cytuje przepisy nie na temat (art. 19o, 385[1]) - poprawia to dopiero agent weryfikujący, ewaluacja w LangSmith pokazała wzrost z 1/3 do 3/3

## Co poprawiałam ręcznie

- Cały kod pisałam sama i sama go poprawiałam po uwagach
- Opisy PR czasem zmieniałam, czasem wklejałam bez zmian

## Jak sprawdzałam

- Uruchamiałam `rag.loaders`, `rag.try_search`, `ai.try_tools`, `agents.try_finance`, `agents.try_graph` i porównywałam wynik z umową i tekstami ustaw w `data/law/`
- Wszystko szło do `main` przez PR z sekcjami Test i Problems
