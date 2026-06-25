from datetime import date

from nu_compliance.models.auslandsbezug import AuslandsbezugResult, NUKonstellation, PflichtStatus
from nu_compliance.models.berufsgenossenschaft import BerufsgenossenschaftResult, BGZustaendigkeit
from nu_compliance.models.bescheinigungen import (
    Bescheinigung,
    BescheinigungsResult,
    EinzelpruefungZusammenfassung,
)
from nu_compliance.models.common import Konfidenz
from nu_compliance.models.handelsregister import (
    Auszugstyp,
    HandelsregisterResult,
    HRStatus,
    Identifikation,
)
from nu_compliance.models.handwerksrecht import Berechtigung, HandwerksrechtResult, HwOAnlage
from nu_compliance.models.mindestlohn import Lohngruppe, MindestlohnRegelung, MindestlohnResult
from nu_compliance.models.sozialkasse import Sozialkasse, SozialkasseResult


def test_handelsregister_result() -> None:
    result = HandelsregisterResult(
        firma="A. W. Aßmus GmbH",
        sitz="Schillerstraße 21, 63667 Nidda, Deutschland",
        hr_nummer="HRB 4696",
        registergericht="Amtsgericht Friedberg",
        status=HRStatus.AKTIV,
        geschaeftsfuehrung=["Max Mustermann"],
        identifikation=Identifikation.EINDEUTIG,
        identifikations_konfidenz=Konfidenz.HOCH,
        auszugstyp=Auszugstyp.KEIN_PDF,
        gewerk_indiz="Dachdecker",
        gewerk_konfidenz=Konfidenz.MITTEL,
        source_url="https://handelsregister.de",
        as_of_date=date(2025, 6, 1),
        status_text="Firma aktiv im Handelsregister eingetragen.",
    )
    assert result.firma == "A. W. Aßmus GmbH"
    assert result.status == HRStatus.AKTIV
    assert len(result.geschaeftsfuehrung) == 1


def test_handwerksrecht_result() -> None:
    result = HandwerksrechtResult(
        eingetragene_taetigkeit="Fliesenleger",
        hwo_anlage_eingetragen=HwOAnlage.A,
        geplante_taetigkeit="Parkettleger",
        hwo_anlage_geplant=HwOAnlage.A,
        berechtigung=Berechtigung.NICHT_BERECHTIGT,
        rechtsgrundlage="§ 1 HwO",
        begruendung="Fliesenleger und Parkettleger sind verschiedene Anlage-A-Gewerke.",
        empfehlung="HwK-Eintragung als Parkettleger erforderlich.",
        source_url="https://zdh.de",
        as_of_date=date(2025, 6, 1),
        status_text="Nicht berechtigt ohne zusätzliche Eintragung.",
    )
    assert result.berechtigung == Berechtigung.NICHT_BERECHTIGT


def test_sozialkasse_result() -> None:
    result = SozialkasseResult(
        gewerk="Dachdeckerarbeiten",
        zustaendige_sozialkasse=Sozialkasse.SOKA_DACH,
        sozialkassenpflicht=True,
        tarifvertrag="VTV-Dach",
        ave_status="allgemeinverbindlich",
        stand_ave="2024-01-01",
        begruendung="Dachdeckerhandwerk unterliegt dem VTV-Dach.",
        source_url="https://soka-dach.de",
        as_of_date=date(2025, 6, 1),
        status_text="SOKA-DACH-pflichtig.",
    )
    assert result.zustaendige_sozialkasse == Sozialkasse.SOKA_DACH
    assert result.sozialkassenpflicht is True


def test_berufsgenossenschaft_result() -> None:
    result = BerufsgenossenschaftResult(
        gewerk="Elektroinstallation",
        zustaendige_bg=BGZustaendigkeit.BG_ETEM,
        rechtsgrundlage="§ 121 Abs. 1 SGB VII",
        wz_code="43.21.0",
        grenzfall=False,
        source_url="https://dguv.de",
        as_of_date=date(2025, 6, 1),
        status_text="BG ETEM zuständig.",
    )
    assert result.zustaendige_bg == BGZustaendigkeit.BG_ETEM


def test_mindestlohn_result_aentg() -> None:
    result = MindestlohnResult(
        gewerk="Dachdeckerhandwerk",
        regelung=MindestlohnRegelung.AENTG,
        tarifvertrag="13. DachdArbbV",
        lohngruppen=[
            Lohngruppe(
                bezeichnung="Lohngruppe 1 (ungelernt)",
                betrag_euro_pro_stunde=14.96,
                gueltig_ab="2026-01-01",
            ),
            Lohngruppe(
                bezeichnung="Lohngruppe 2 (Geselle)",
                betrag_euro_pro_stunde=16.60,
                gueltig_ab="2026-01-01",
            ),
        ],
        ave_status="allgemeinverbindlich per 13. DachdArbbV",
        hinweis="AEntG-Branchen-Mindestlohn gilt vorrangig vor MiLoG",
        source_url="https://soka-dach.de",
        as_of_date=date(2025, 6, 1),
        status_text="AEntG-Branchen-Mindestlohn Dachdeckerhandwerk gilt.",
    )
    assert result.regelung == MindestlohnRegelung.AENTG
    assert len(result.lohngruppen) == 2
    assert result.lohngruppen[0].betrag_euro_pro_stunde == 14.96


def test_auslandsbezug_inland() -> None:
    result = AuslandsbezugResult(
        nu_konstellation=NUKonstellation.INLAND,
        auslaendische_arbeitnehmer="nein",
        a1_bescheinigung=PflichtStatus.NICHT_ERFORDERLICH,
        aentg_einschlaegig=False,
        entsendemeldung=PflichtStatus.NICHT_ERFORDERLICH,
        bauabzugsteuer=PflichtStatus.NICHT_ERFORDERLICH,
        aufenthaltstitel=PflichtStatus.NICHT_ERFORDERLICH,
        source_url="",
        as_of_date=date(2025, 6, 1),
        status_text="Kein Auslandsbezug.",
    )
    assert result.nu_konstellation == NUKonstellation.INLAND


def test_bescheinigungen_result() -> None:
    result = BescheinigungsResult(
        firmenname="A. W. Aßmus GmbH",
        gewerk="Dachdeckerarbeiten",
        sitz="Nidda, Deutschland",
        zusammenfassung=EinzelpruefungZusammenfassung(
            handelsregister="Aktiv, HRB 4696 Friedberg",
            sozialkasse="SOKA-DACH-pflichtig",
            berufsgenossenschaft="BG BAU",
        ),
        universell_erforderlich=[
            Bescheinigung(nummer="1", bezeichnung="Handwerkskarte", termin="vor Auftragserteilung"),
            Bescheinigung(nummer="2", bezeichnung="Gewerbeanmeldung", termin="vor Auftragserteilung"),
        ],
        ausland_zusatz=[],
        klaerungsbeduertig=[],
        source_url="Anlage 3",
        as_of_date=date(2025, 6, 1),
        status_text="Bescheinigungsliste erstellt.",
    )
    assert len(result.universell_erforderlich) == 2
    assert result.ausland_zusatz == []
