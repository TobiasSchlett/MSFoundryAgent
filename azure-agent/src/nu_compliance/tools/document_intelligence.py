from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest, DocumentAnalysisFeature
from azure.core.credentials import AzureKeyCredential
from azure.identity import DefaultAzureCredential

from nu_compliance.models.handelsregister import Auszugstyp, HRAuszugParseResult


def _detect_auszugstyp(text: str) -> Auszugstyp:
    text_lower = text.lower()
    if "chronologischer" in text_lower or "chronologischer ausdruck" in text_lower:
        return Auszugstyp.CD
    if "aktueller ausdruck" in text_lower or "aktueller abdruck" in text_lower:
        return Auszugstyp.AD
    if "historischer" in text_lower:
        return Auszugstyp.HD
    return Auszugstyp.CD


def create_client(endpoint: str, key: str = "") -> DocumentIntelligenceClient:
    if key:
        credential = AzureKeyCredential(key)
    else:
        credential = DefaultAzureCredential()  # type: ignore[assignment]
    return DocumentIntelligenceClient(endpoint=endpoint, credential=credential)


async def parse_hr_auszug(
    client: DocumentIntelligenceClient,
    pdf_bytes: bytes,
) -> HRAuszugParseResult:
    poller = client.begin_analyze_document(
        "prebuilt-layout",
        AnalyzeDocumentRequest(bytes_source=pdf_bytes),
        features=[DocumentAnalysisFeature.STYLE_FONT],
    )
    result = poller.result()

    full_text = result.content or ""

    tables: list[dict[str, str]] = []
    if result.tables:
        for table in result.tables:
            for cell in table.cells:
                tables.append({
                    "row": str(cell.row_index),
                    "col": str(cell.column_index),
                    "content": cell.content or "",
                })

    auszugstyp = _detect_auszugstyp(full_text)
    confidence = result.pages[0].spans[0].length / max(len(pdf_bytes), 1) if result.pages else 0.5

    return HRAuszugParseResult(
        auszugstyp=auszugstyp,
        extracted_text=full_text,
        tables=tables,
        confidence=min(confidence, 1.0),
    )
