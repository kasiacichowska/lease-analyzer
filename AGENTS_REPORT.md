# Raport - AI w projekcie

## Jakie narzędzia

- Claude (Anthropic) w projekcie na claude.ai - jedyne narzędzie AI, którego używałam

## Do czego

- Lekcje - teoria krok po kroku przed każdą częścią projektu (API, RAG, agenty, LangGraph)
- Architektura - Claude zaproponował, jakie foldery i pliki zrobić (sama struktura, bez kodu w środku)
- Sprawdzanie mojego kodu i szukanie błędów w tracebackach
- Prompty - najpierw sama napisałam `FINANCE_PROMPT`, Claude uporządkował go w sekcje, a potem na jego podstawie napisał na moją prośbę `TERMINATION_PROMPT`, `REPAIRS_PROMPT`, `CLAUSES_PROMPT` i `FINAL_PROMPT`
- Szkice opisów PR
- Nazwy gałęzi i commitów
- Ten raport - napisał go Claude, ja dałam treść (czego używałam, co działało, co poprawiałam) i poprawiłam w odpowiednich miejscach

## Jak skonfigurowałam

- Claude nie pisze kodu aplikacji, tylko tłumaczy, podpowiada (na prośbę) i sprawdza
- Repo tylko do odczytu, bez `.env`, bez uruchamiania kodu (wyniki wklejałam ja, jeżeli miałam wątpliwośći lub pojawiał się błąd)

## Co zadziałało

- Znajdowanie błędów w moim kodzie - literówka `ai.scehmas` w imporcie, zły nawias w `return` węzła grafu, `UnboundLocalError` przez nadpisaną zmienną
- SAOS zwracał 400 - okazało się, że `DISTRICT` trzeba podać w `ccCourtType`
- `DU/2025/413` to ustawa zmieniająca, tekst jednolity to `DU/2023/725`
- Klasa `Judgment`, kiedy model zwracał wyroki w złym formacie (`ValidationError`)

## Co nie zadziałało

- Podpowiedź do numeru artykułu w metadanych dawała tylko "Art." - poprawiona
- Model OpenAI mimo promptów czasem cytuje przepisy nie na temat (art. 19o, 37) i powtarza ten sam paragraf w dwóch sekcjach

## Co poprawiałam ręcznie

- Cały kod pisałam sama i sama go poprawiałam po uwagach
- Opisy PR czasem zmieniałam, czasem wklejałam bez zmian

## Jak sprawdzałam

- Uruchamiałam `rag.loaders`, `rag.try_search`, `ai.try_tools`, `agents.try_finance`, `agents.try_graph` i porównywałam wynik z umową i tekstami ustaw w `data/law/`
- Wszystko szło do `main` przez PR z sekcjami Test i Problems
