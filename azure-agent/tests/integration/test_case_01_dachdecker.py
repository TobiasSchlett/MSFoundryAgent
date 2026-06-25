"""
Testfall 1: A. W. Aßmus GmbH, Dachdeckerarbeiten, Inland

Erwartet:
- Handelsregister: aktiv, Sitz Nidda
- Sozialkasse: SOKA-DACH
- BG: BG BAU
- Auslandsbezug: keiner
- Bescheinigungen: HwK-Eintragung, SOKA-DACH-Variante, BG-BAU-Variante
- Punkt 7 (Gemeinsame Vollmacht SOKA BAU + BG BAU) entfällt
"""

import pytest
from httpx import ASGITransport, AsyncClient


@pytest.fixture
def anyio_backend() -> str:
    return "asyncio"


@pytest.mark.skipif(
    True,
    reason="Requires Azure AI Agent Service connection — run manually with valid .env",
)
@pytest.mark.anyio
async def test_full_check_dachdecker() -> None:
    from nu_compliance.main import create_app

    app = create_app()
    transport = ASGITransport(app=app)

    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.post(
            "/chat/full-check",
            json={
                "firmenname": "A. W. Aßmus GmbH",
                "gewerk": "Dachdeckerarbeiten",
                "sitz": "Nidda, Deutschland",
                "hr_nummer": "HRB 4696",
                "registergericht": "Amtsgericht Friedberg",
                "auslandsbezug": False,
                "auslaendische_an": False,
            },
        )

        assert response.status_code == 200
        data = response.json()
        results = data["results"]

        assert "handelsregister" in results
        assert "sozialkasse" in results
        assert "berufsgenossenschaft" in results
        assert "bescheinigungen" in results

        assert "kein Auslandsbezug" in results.get("auslandsbezug", "")

        sozialkasse = results["sozialkasse"].lower()
        assert "soka-dach" in sozialkasse or "soka_dach" in sozialkasse

        bg = results["berufsgenossenschaft"].lower()
        assert "bg bau" in bg
