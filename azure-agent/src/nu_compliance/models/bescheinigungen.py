from pydantic import BaseModel, Field

from nu_compliance.models.common import SkillResultBase


class Bescheinigung(BaseModel):
    nummer: str = Field(..., description="Punkt-Nummer (1-12, A1-A5)")
    bezeichnung: str = Field(..., description="Name der Bescheinigung")
    termin: str = Field(..., description="Spätester Vorlagetermin")


class EinzelpruefungZusammenfassung(BaseModel):
    handelsregister: str = Field("", description="2-3 Zeilen Kernbefund")
    handwerksrecht: str = Field("", description="2-3 Zeilen Kernbefund")
    sozialkasse: str = Field("", description="2-3 Zeilen Kernbefund")
    berufsgenossenschaft: str = Field("", description="2-3 Zeilen Kernbefund")
    mindestlohn: str = Field("", description="2-3 Zeilen Kernbefund")
    auslandsbezug: str = Field("kein Auslandsbezug", description="2-3 Zeilen oder 'kein Auslandsbezug'")


class BescheinigungsResult(SkillResultBase):
    firmenname: str = Field(..., description="Geprüfte Firma")
    gewerk: str = Field(..., description="Geplantes Gewerk")
    sitz: str = Field(..., description="Stadt, Land")
    zusammenfassung: EinzelpruefungZusammenfassung = Field(...)
    universell_erforderlich: list[Bescheinigung] = Field(
        default_factory=list,
        description="Bescheinigungen nach Anlage 3 Seite 1",
    )
    ausland_zusatz: list[Bescheinigung] = Field(
        default_factory=list,
        description="Ausland-Zusatz nach Anlage 3 Seite 2 (leer wenn kein Auslandsbezug)",
    )
    klaerungsbeduertig: list[str] = Field(
        default_factory=list,
        description="Offene Klärungspunkte",
    )
