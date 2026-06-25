# NU-Compliance-Agent (Azure AI Foundry)

Compliance-Vorprüfung von Nachunternehmern für deutsche Bau-Generalunternehmen. Migriert von Microsoft Copilot Studio auf Azure AI Foundry mit Azure AI Agent Service.

## Architektur

Multi-Agent-Pattern mit Orchestrator und 7 Fach-Agents:

| Agent | Aufgabe |
|---|---|
| orchestrator | Routing + Phasen-Workflow |
| handelsregister | Firmen-Stammdaten (HR-Nummer, GF, Sitz) |
| handwerksrecht | HwO-Berechtigung (Anlage A/B) |
| sozialkasse | SOKA-Zuordnung (BAU/DACH/GERÜST/MAL) |
| berufsgenossenschaft | BG-Zuständigkeit |
| mindestlohn | AEntG/MiLoG-Ermittlung (DB-basiert) |
| auslandsbezug | Entsendung, A1, Bauabzugssteuer |
| bescheinigungen | Finale Bescheinigungsliste (Anlage 3) |

## Voraussetzungen

- Python 3.11+
- Azure-Subscription mit den folgenden Ressourcen (siehe PLAN.md Abschnitt 8)

## Azure-Ressourcen anlegen

1. **Resource Group:** `rg-nucompliance-dev` (Region: West Europe)
2. **AI Foundry Hub + Project:** `aih-nucompliance-dev` / `aip-nucompliance-dev`
3. **Azure OpenAI:** Deployment `gpt-4o` im AI Foundry Project
4. **Bing Search:** `bing-nucompliance-dev` → Connection im AI Foundry Project herstellen
5. **Document Intelligence:** `di-nucompliance-dev` (für HR-Auszug-Parsing)
6. **Storage Account:** `stnucompliancedev`
7. **Application Insights:** `appi-nucompliance-dev`
8. **Key Vault:** `kv-nucompliance-dev`

## Setup

```bash
cd azure-agent

# Virtual Environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Dependencies
pip install -e ".[dev]"

# Konfiguration
cp .env.example .env
# .env ausfüllen mit Azure Connection Strings (siehe unten)

# Mindestlohn-Datenbank seeden
python -c "
from nu_compliance.tools.mindestlohn_db import MindestlohnRepository
repo = MindestlohnRepository('data/mindestlohn.db')
count = repo.seed_from_csv('data/seed_mindestlohn.csv')
print(f'{count} records seeded')
"
```

## .env Variablen

```
AZURE_AI_PROJECT_CONNECTION_STRING=<aus AI Foundry Project → Settings → Connection string>
AZURE_OPENAI_DEPLOYMENT=gpt-4o
BING_CONNECTION_NAME=<Name der Bing-Connection im AI Foundry Project>
AZURE_DOCUMENT_INTELLIGENCE_ENDPOINT=https://di-nucompliance-dev.cognitiveservices.azure.com/
AZURE_DOCUMENT_INTELLIGENCE_KEY=<Key oder leer bei Managed Identity>
APPLICATIONINSIGHTS_CONNECTION_STRING=<aus Application Insights → Connection string>
```

## Starten

```bash
uvicorn nu_compliance.main:app --reload --host 0.0.0.0 --port 8000
```

## API-Endpoints

### Health Check
```
GET /health
```

### Einzelfrage (ein Skill)
```
POST /chat/skill
{
  "skill": "mindestlohn",
  "message": "Wie hoch ist der Mindestlohn für Dachdecker?"
}
```

### Gesamtprüfung (alle Skills)
```
POST /chat/full-check
{
  "firmenname": "A. W. Aßmus GmbH",
  "gewerk": "Dachdeckerarbeiten",
  "sitz": "Nidda, Deutschland",
  "hr_nummer": "HRB 4696",
  "registergericht": "Amtsgericht Friedberg",
  "auslandsbezug": false,
  "auslaendische_an": false
}
```

### HR-Auszug hochladen
```
POST /upload-hr-auszug
Content-Type: multipart/form-data
file: <PDF-Datei>
```

## Tests

```bash
# Unit-Tests (ohne Azure-Verbindung)
pytest tests/test_models.py tests/test_mindestlohn_db.py -v

# Integration-Tests (benötigt gültige .env mit Azure-Verbindung)
pytest tests/integration/ -v --no-header
```

## Projektstruktur

```
azure-agent/
├── data/                    # Datenbanken + Knowledge-Dateien
├── src/nu_compliance/
│   ├── agents/              # Agent-Definitionen + Prompts
│   ├── api/                 # FastAPI Endpoints
│   ├── models/              # Pydantic Output-Schemas
│   ├── tools/               # Tool-Funktionen (DB, Document Intelligence)
│   └── observability/       # OpenTelemetry Setup
└── tests/                   # Unit + Integration Tests
```

## Weiterführende Dokumente

- `PLAN.md` — Architektur-Plan mit Begründungen
- `TEST_CASES.md` — 10 Testfälle aus dem PoC
- `MIGRATION_NOTES.md` — Unterschiede zur Copilot-Studio-Version
