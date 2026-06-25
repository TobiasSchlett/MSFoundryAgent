from enum import Enum

from pydantic import Field

from nu_compliance.models.common import SkillResultBase


class Sozialkasse(str, Enum):
    SOKA_BAU = "SOKA-BAU"
    SOKA_DACH = "SOKA-DACH"
    SOKA_GERUESTBAU = "SOKA-GERÜSTBAU"
    SOKA_MAL = "SOKA-MAL"
    KEINE = "keine"


class SozialkasseResult(SkillResultBase):
    gewerk: str = Field(..., description="Geprüftes Gewerk")
    zustaendige_sozialkasse: Sozialkasse = Field(..., description="Zuständige Sozialkasse")
    sozialkassenpflicht: bool = Field(..., description="Ob Sozialkassenpflicht besteht")
    tarifvertrag: str | None = Field(None, description="Name des einschlägigen Tarifvertrags")
    ave_status: str = Field(..., description="Allgemeinverbindlich oder nicht")
    stand_ave: str | None = Field(None, description="Datum der aktuellen AVE")
    begruendung: str = Field(..., description="Begründung in 2-3 Sätzen")
