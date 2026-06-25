from enum import Enum

from pydantic import Field

from nu_compliance.models.common import SkillResultBase


class NUKonstellation(str, Enum):
    INLAND = "Inland"
    EU_EWR = "EU-EWR"
    EFTA = "EFTA"
    DRITTSTAAT = "Drittstaat"


class PflichtStatus(str, Enum):
    PFLICHTIG = "pflichtig"
    NICHT_ANWENDBAR = "nicht anwendbar"
    NICHT_ERFORDERLICH = "nicht erforderlich"


class AuslandsbezugResult(SkillResultBase):
    nu_konstellation: NUKonstellation = Field(..., description="Inland / EU / EFTA / Drittstaat")
    auslaendische_arbeitnehmer: str = Field(..., description="ja / nein / gemischt")
    a1_bescheinigung: PflichtStatus = Field(..., description="Status A1-Bescheinigung")
    aentg_einschlaegig: bool = Field(..., description="Ob AEntG anwendbar")
    entsendemeldung: PflichtStatus = Field(..., description="Status Entsendemeldung")
    bauabzugsteuer: PflichtStatus = Field(..., description="Status Bauabzugsteuer")
    aufenthaltstitel: PflichtStatus = Field(..., description="Status Aufenthaltstitel")
    hinweise: str = Field("", description="Sonderfälle, § 14 AEntG GU-Haftung etc.")
    web_quellen: list[str] = Field(default_factory=list, description="Recherchierte URLs")
