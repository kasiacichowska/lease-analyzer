from pypdf import PdfReader
from pypdf.errors import PdfReadError

def readPDF(path):
    try: 
        reader = PdfReader(path)
    except PdfReadError as e:
        raise PdfReadError("Niepoprawny PDF.")
    except FileNotFoundError as e:
        raise FileNotFoundError("Brak pliku") 
    
    all_pages_content = ""

    for page in reader.pages:
        all_pages_content += page.extract_text() + '\n'

    if not all_pages_content.strip():
        raise ValueError("Brak zawartości")

    return all_pages_content
