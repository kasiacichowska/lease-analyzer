import pytest
from ai.pdf_reader import readPDF
from pypdf.errors import PdfReadError
import io

def test_reads_contract():
    text = readPDF("data/umowa.pdf")
    assert "Najemca" in text

def test_missing_file():
    with pytest.raises(FileNotFoundError):
        readPDF("data/not_exist.pdf")

def test_isnt_pdf():
    with pytest.raises(PdfReadError):
        readPDF(io.BytesIO(b"nie PDF"))