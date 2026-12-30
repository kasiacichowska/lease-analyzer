from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_endpoint_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_isnt_pdf():
    response = client.post(
        "/analyze", files={"file": ("umowa.txt", b"tekst", "text/plain")}
    )
    assert response.status_code == 400


def test_broken_pdf():
    response = client.post(
        "/analyze", files={"file": ("umowa.pdf", b"to nie jest pdf", "application/pdf")}
    )
    assert response.status_code == 400
