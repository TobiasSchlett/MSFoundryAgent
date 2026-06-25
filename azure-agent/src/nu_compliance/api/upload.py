from fastapi import APIRouter, HTTPException, UploadFile

from nu_compliance.models.handelsregister import HRAuszugParseResult

router = APIRouter()


@router.post("/upload-hr-auszug", response_model=HRAuszugParseResult)
async def upload_hr_auszug(file: UploadFile) -> HRAuszugParseResult:
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Nur PDF-Dateien werden akzeptiert")

    if file.size and file.size > 20 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="Datei zu groß (max. 20 MB)")

    pdf_bytes = await file.read()

    from nu_compliance.main import app_state

    if app_state.doc_intel_client is None:
        raise HTTPException(
            status_code=503,
            detail="Document Intelligence nicht konfiguriert",
        )

    from nu_compliance.tools.document_intelligence import parse_hr_auszug

    result = await parse_hr_auszug(app_state.doc_intel_client, pdf_bytes)
    return result
