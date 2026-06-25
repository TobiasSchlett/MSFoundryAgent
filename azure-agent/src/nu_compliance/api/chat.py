from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from nu_compliance.agents.orchestrator import ComplianceOrchestrator

router = APIRouter()


class SingleSkillRequest(BaseModel):
    skill: str = Field(
        ...,
        description="Name des Skills: handelsregister, handwerksrecht, sozialkasse, "
        "berufsgenossenschaft, mindestlohn, auslandsbezug, bescheinigungen",
    )
    message: str = Field(..., description="Anfrage an den Skill")


class FullCheckRequest(BaseModel):
    firmenname: str
    gewerk: str
    sitz: str
    hr_nummer: str | None = None
    registergericht: str | None = None
    auslandsbezug: bool = False
    auslaendische_an: bool = False
    hr_auszug_text: str | None = None


class ChatResponse(BaseModel):
    results: dict[str, str]


VALID_SKILLS = {
    "handelsregister",
    "handwerksrecht",
    "sozialkasse",
    "berufsgenossenschaft",
    "mindestlohn",
    "auslandsbezug",
    "bescheinigungen",
}


def get_orchestrator() -> ComplianceOrchestrator:
    from nu_compliance.main import app_state

    if app_state.orchestrator is None:
        raise HTTPException(status_code=503, detail="Orchestrator nicht initialisiert")
    return app_state.orchestrator


@router.post("/chat/skill", response_model=ChatResponse)
async def chat_single_skill(
    request: SingleSkillRequest,
    orchestrator: ComplianceOrchestrator = Depends(get_orchestrator),
) -> ChatResponse:
    if request.skill not in VALID_SKILLS:
        raise HTTPException(
            status_code=400,
            detail=f"Unbekannter Skill: {request.skill}. Gültig: {', '.join(sorted(VALID_SKILLS))}",
        )
    response = orchestrator.run_single_skill(request.skill, request.message)
    return ChatResponse(results={request.skill: response})


@router.post("/chat/full-check", response_model=ChatResponse)
async def chat_full_check(
    request: FullCheckRequest,
    orchestrator: ComplianceOrchestrator = Depends(get_orchestrator),
) -> ChatResponse:
    results = orchestrator.run_full_check(
        firmenname=request.firmenname,
        gewerk=request.gewerk,
        sitz=request.sitz,
        hr_nummer=request.hr_nummer,
        registergericht=request.registergericht,
        auslandsbezug=request.auslandsbezug,
        auslaendische_an=request.auslaendische_an,
        hr_auszug_text=request.hr_auszug_text,
    )
    return ChatResponse(results=results)
