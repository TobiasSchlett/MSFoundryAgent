from enum import Enum

from pydantic import BaseModel, Field

from nu_compliance.models.common import SkillResultBase


class MindestlohnRegelung(str, Enum):
    AENTG = "AEntG-Branchen-Mindestlohn"
    MILOG = "Gesetzlicher Mindestlohn (MiLoG)"


class Lohngruppe(BaseModel):
    bezeichnung: str = Field(..., description="z.B. 'Lohngruppe 1 (Helfer)'")
    betrag_euro_pro_stunde: float = Field(..., description="€/h")
    region: str = Field("bundesweit", description="bundesweit / West / Ost / Berlin")
    gueltig_ab: str = Field(..., description="Datum ab dem der Betrag gilt")


class MindestlohnResult(SkillResultBase):
    gewerk: str = Field(..., description="Geprüftes Gewerk")
    regelung: MindestlohnRegelung = Field(..., description="AEntG oder MiLoG")
    tarifvertrag: str | None = Field(None, description="Name des Tarifvertrags (nur bei AEntG)")
    lohngruppen: list[Lohngruppe] = Field(default_factory=list, description="Alle Lohngruppen")
    ave_status: str | None = Field(None, description="AVE-Status (nur bei AEntG)")
    hinweis: str | None = Field(None, description="z.B. Vorrang-Hinweis AEntG vor MiLoG")
