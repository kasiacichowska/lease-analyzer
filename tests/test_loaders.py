from rag.loaders import clean_kc, load_law_documents, split_articles


def test_load_law_docs():
    docs = load_law_documents()
    assert len(docs) == 120


def test_split_articles():
    text = "Art. 1. Treść.\nArt. 385[1]. Treść."
    split_text = split_articles(text, "Test")
    assert len(split_text) == 2
    assert split_text[1].metadata["article"] == "Art. 385[1]."


def test_clean_kc():
    text = "Art. 1. Treść.\nDziennik Ustaw – 5 – Poz. 795\nArt. 2. Treść."
    clean_text = clean_kc(text)
    assert "Dziennik Ustaw" not in clean_text
