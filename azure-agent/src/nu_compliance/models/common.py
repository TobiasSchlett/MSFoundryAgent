from datetime import date
from enum import Enum

from pydantic import BaseModel, Field


class Konfidenz(str, Enum):
    HOCH = "hoch"
    MITTEL = "mittel"
    NIEDRIG = "niedrig"


class SkillResultBase(BaseModel):
    source_url: str = Field(..., description="Konkrete Quell-URL oder Knowledge-Dokumentname")
    as_of_date: date = Field(..., description="Stand-Datum der Recherche (TT.MM.JJJJ)")
    status_text: str = Field(..., description="Einzeiliger Zusammenfassungssatz")
