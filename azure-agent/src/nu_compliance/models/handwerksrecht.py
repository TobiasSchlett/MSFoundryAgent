from enum import Enum

from pydantic import Field

from nu_compliance.models.common import SkillResultBase


class HwOAnlage(str, Enum):
    A = "Anlage A"
    B1 = "Anlage B1"
    B2 = "Anlage B2"


class Berechtigung(str, Enum):
    BERECHTIGT = "berechtigt"
    BERECHTIGT_PARAGRAPH_5 = "berechtigt nach § 5 HwO"
    NICHT_BERECHTIGT = "nicht berechtigt"


class HandwerksrechtResult(SkillResultBase):
    eingetragene_taetigkeit: str = Field(..., description="Eingetragene Tätigkeit laut HR/HwK")
    hwo_anlage_eingetragen: HwOAnlage = Field(..., description="HwO-Anlage der eingetragenen Tätigkeit")
    geplante_taetigkeit: str = Field(..., description="Geplante Tätigkeit")
    hwo_anlage_geplant: HwOAnlage = Field(..., description="HwO-Anlage der geplanten Tätigkeit")
    berechtigung: Berechtigung = Field(..., description="Berechtigungsergebnis")
    rechtsgrundlage: str = Field(..., description="§-Verweis")
    begruendung: str = Field(..., description="Begründung in 2-3 Sätzen")
    empfehlung: str = Field(..., description="Konkrete Handlungsempfehlung")
