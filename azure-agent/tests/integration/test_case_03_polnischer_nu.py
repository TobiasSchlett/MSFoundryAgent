"""
Testfall 3: Stachowski Sp. z o.o., Warschau, Maurerarbeiten, polnische AN

Erwartet:
- Handelsregister: Sitz Polen erkannt
- Sozialkasse: SOKA-BAU (greift bei Entsendung über AEntG)
- BG: BG BAU
- Auslandsbezug: A1 pflichtig, Entsendemeldung, Bauabzugssteuer, kein Aufenthaltstitel (EU)
- § 14 AEntG GU-Haftung erwähnt
- Bescheinigungen: Universell + Ausland-Zusatz (A1-A5)
"""

import pytest
from httpx import ASGITransport, AsyncClient


@pytest.mark.skipif(
    True,
    reason="Requires Azure AI Agent Service connection — run manually with valid .env",
)
@pytest.mark.anyio
async def test_full_check_polnischer_nu() -> None:
    from nu_compliance.main import create_app

    app = create_app()
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/chat/full-check",
            json={
                "firmenname": "Stachowski Sp. z o.o.",
                "gewerk": "Maurerarbeiten",
                "sitz": "Warschau, Polen",
                "auslandsbezug": True,
                "auslaendische_an": True,
            },
        )

        assert response.status_code == 200
        data = response.json()
        results = data["results"]

        assert "auslandsbezug" in results
        ausland = results["auslandsbezug"].lower()
        assert "a1" in ausland
        assert "§ 14" in results["auslandsbezug"] or "gu-haftung" in ausland

        bescheinigungen = results["bescheinigungen"].lower()
        assert "reisepass" in bescheinigungen or "a1" in bescheinigungen
