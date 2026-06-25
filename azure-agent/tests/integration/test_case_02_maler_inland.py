"""
Testfall 2: Müllermann Bau GmbH, Maurerarbeiten, Inland

Erwartet:
- Sozialkasse: SOKA-BAU
- BG: BG BAU
- Punkt 7 AUSGEGEBEN als "Gemeinsame Vollmacht SOKA BAU + BG BAU" (E1)
- Punkt 8 als "Vollmacht BG BAU"
"""

import pytest
from httpx import ASGITransport, AsyncClient


@pytest.mark.skipif(
    True,
    reason="Requires Azure AI Agent Service connection — run manually with valid .env",
)
@pytest.mark.anyio
async def test_full_check_maurer_inland() -> None:
    from nu_compliance.main import create_app

    app = create_app()
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/chat/full-check",
            json={
                "firmenname": "Müllermann Bau GmbH",
                "gewerk": "Maurerarbeiten und Beton",
                "sitz": "Köln, Deutschland",
                "hr_nummer": "HRB 12345",
                "registergericht": "Amtsgericht Köln",
                "auslandsbezug": False,
                "auslaendische_an": False,
            },
        )

        assert response.status_code == 200
        data = response.json()
        results = data["results"]

        sozialkasse = results["sozialkasse"].lower()
        assert "soka-bau" in sozialkasse or "soka_bau" in sozialkasse

        bg = results["berufsgenossenschaft"].lower()
        assert "bg bau" in bg

        bescheinigungen = results["bescheinigungen"].lower()
        assert "gemeinsame vollmacht" in bescheinigungen or "vollmacht soka bau" in bescheinigungen
