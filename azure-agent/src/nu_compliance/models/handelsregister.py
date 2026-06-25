from enum import Enum

from pydantic import BaseModel, Field

from nu_compliance.models.common import Konfidenz, SkillResultBase


class HRStatus(str, Enum):
    AKTIV = "aktiv"
    GELOESCHT = "gelöscht"
    INSOLVENZ = "Insolvenz"


class Identifikation(str, Enum):
    EINDEUTIG = "eindeutig"
    MEHRDEUTIG = "mehrdeutig"
    NICHT_GEFUNDEN = "nicht gefunden"


class Auszugstyp(str, Enum):
    AD = "AD"
    CD = "CD"
    HD = "HD"
    KEIN_PDF = "kein PDF"


class HandelsregisterResult(SkillResultBase):
    firma: str = Field(..., description="Firmenname inkl. Rechtsform")
    sitz: str = Field(..., description="Straße, PLZ Ort, Land")
    hr_nummer: str | None = Field(None, description="HRB/HRA-Nummer")
    registergericht: str | None = Field(None, description="Amtsgericht")
    status: HRStatus = Field(..., description="aktiv / gelöscht / Insolvenz")
    eingetragen_seit: str | None = Field(None, description="Datum der Eintragung")
    geschaeftsfuehrung: list[str] = Field(
        default_factory=list,
        description="ALLE aktuell aktiven Geschäftsführer",
    )
    prokura: list[str] = Field(default_factory=list, description="Aktuelle Prokuristen")
    gesellschafter: list[str] = Field(
        default_factory=list,
        description="Aktuelle Gesellschafter mit Anteilen",
    )
    unternehmensgegenstand: str = Field(
        "nur über HR-Auszug-PDF abrufbar",
        description="Unternehmensgegenstand aus HR",
    )
    gewerk_indiz: str | None = Field(None, description="Abgeleitetes Gewerk-Indiz")
    gewerk_konfidenz: Konfidenz | None = Field(None, description="Konfidenz des Gewerk-Indizes")
    auszugstyp: Auszugstyp = Field(Auszugstyp.KEIN_PDF, description="Typ des HR-Auszugs")
    identifikation: Identifikation = Field(..., description="Identifikations-Ergebnis")
    identifikations_konfidenz: Konfidenz = Field(..., description="Konfidenz der Identifikation")


class HRAuszugParseResult(BaseModel):
    auszugstyp: Auszugstyp
    extracted_text: str
    tables: list[dict[str, str]] = Field(default_factory=list)
    confidence: float = Field(ge=0.0, le=1.0)
