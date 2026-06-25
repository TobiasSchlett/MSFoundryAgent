from enum import Enum

from pydantic import Field

from nu_compliance.models.common import SkillResultBase


class BGZustaendigkeit(str, Enum):
    BG_BAU = "BG BAU"
    BG_ETEM = "BG ETEM"
    BG_HM = "BG HM"
    BG_VERKEHR = "BG Verkehr"
    VBG = "VBG"
    ANDERE = "andere"


class BerufsgenossenschaftResult(SkillResultBase):
    gewerk: str = Field(..., description="Geprüftes Gewerk")
    zustaendige_bg: BGZustaendigkeit = Field(..., description="Zuständige BG")
    rechtsgrundlage: str = Field(..., description="§-Verweis")
    wz_code: str | None = Field(None, description="WZ-Klassifikationsnummer")
    grenzfall: bool = Field(False, description="Ob ein Grenzfall vorliegt")
    grenzfall_hinweis: str | None = Field(None, description="Hinweis zu Grenzfall-Aspekten")
