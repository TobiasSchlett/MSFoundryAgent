from datetime import date

from nu_compliance.tools.mindestlohn_db import MindestlohnRepository


def test_empty_db_returns_not_found(tmp_db: MindestlohnRepository) -> None:
    result = tmp_db.get_mindestlohn("Dachdeckerhandwerk")
    assert result.found is False
    assert result.records == []


def test_seed_and_query_dachdecker(seeded_db: MindestlohnRepository) -> None:
    result = seeded_db.get_mindestlohn("Dachdeckerhandwerk", stichtag=date(2026, 6, 1))
    assert result.found is True
    assert len(result.records) == 2

    lg1 = next(r for r in result.records if "ungelernt" in r.lohngruppe)
    assert lg1.betrag_euro_pro_stunde == 14.96
    assert lg1.quelle_url == "https://www.soka-dach.de"

    lg2 = next(r for r in result.records if "Geselle" in r.lohngruppe)
    assert lg2.betrag_euro_pro_stunde == 16.60


def test_milog_fallback(seeded_db: MindestlohnRepository) -> None:
    result = seeded_db.get_mindestlohn("Elektroinstallation")
    assert result.found is False
    assert result.milog_betrag == 12.82
    assert result.milog_quelle_url == "https://www.bmas.de/DE/Arbeit/Arbeitsrecht/Mindestlohn/mindestlohn.html"


def test_bauhauptgewerbe_regions(seeded_db: MindestlohnRepository) -> None:
    result = seeded_db.get_mindestlohn("Bauhauptgewerbe", stichtag=date(2025, 6, 1))
    assert result.found is True

    regions = {r.region for r in result.records}
    assert "bundesweit" in regions or "West" in regions

    lg2_records = [r for r in result.records if "Fachwerker" in r.lohngruppe]
    assert len(lg2_records) >= 2


def test_stichtag_filters_correctly(seeded_db: MindestlohnRepository) -> None:
    result = seeded_db.get_mindestlohn("Dachdeckerhandwerk", stichtag=date(2025, 6, 1))
    assert result.found is False


def test_case_insensitive_lookup(seeded_db: MindestlohnRepository) -> None:
    result = seeded_db.get_mindestlohn("dachdeckerhandwerk", stichtag=date(2026, 6, 1))
    assert result.found is True
