from fastapi import FastAPI, File, HTTPException, UploadFile
from pypdf.errors import PdfReadError

from agents.graph import build_graph
from ai.pdf_reader import readPDF
from backend.schemas import AnalysisResponse

app = FastAPI(title="Analizator umów najmu")
graph = build_graph()


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze", response_model=AnalysisResponse)
def analyze(file: UploadFile = File(...)):
    if (file.content_type) != "application/pdf":
        raise HTTPException(status_code=400, detail="Plik nie jest pdfem")
    try:
        pdf = readPDF(file.file)
    except (PdfReadError, ValueError):
        raise HTTPException(status_code=400, detail="Nie da się przeczytać pdf.")

    from_graph = graph.invoke({"contract_text": pdf})

    summary = from_graph["summary"]
    verified_reports = from_graph["verified_reports"]

    return AnalysisResponse(summary=summary, reports=verified_reports)
