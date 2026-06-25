# Migrationsplan: NU-Compliance-Agent → Azure AI Foundry

## 1. Architektur-Übersicht

```mermaid
graph TB
    subgraph "Client Layer"
        UI[Bestehendes HTML-Frontend]
        API_CLIENT[API Consumer]
    end

    subgraph "FastAPI Layer"
        HEALTH[GET /health]
        CHAT[POST /chat]
        UPLOAD[POST /upload-hr-auszug]
    end

    subgraph "Azure AI Agent Service"
        ORCH[Orchestrator-Agent]

        subgraph "Connected Agents (Sub-Agents)"
            HR[handelsregister-agent]
            HW[handwerksrecht-agent]
            SK[sozialkasse-agent]
            BG[berufsgenossenschaft-agent]
            ML[mindestlohn-agent]
            AU[auslandsbezug-agent]
            BE[bescheinigungen-agent]
        end
    end

    subgraph "Tool Functions (Python)"
        WEB_SEARCH[bing_grounding / web_search]
        DOC_INTEL[Azure Document Intelligence]
        MINDESTLOHN_DB[Mindestlohn-Datenbank SQLite]
        FILE_SEARCH[File Search Vector Store]
    end

    subgraph "Knowledge (Vector Stores)"
        VS_TARIF[Tarifverträge VTV/RTV]
        VS_ANLAGE[Anlage 3]
        VS_AUSLAND[Wissensquelle Ausland]
    end

    subgraph "Observability"
        OTEL[OpenTelemetry SDK]
        APPINS[Azure Application Insights]
    end

    UI --> CHAT
    API_CLIENT --> CHAT
    UI --> UPLOAD
    CHAT --> ORCH
    UPLOAD --> DOC_INTEL

    ORCH --> HR
    ORCH --> HW
    ORCH --> SK
    ORCH --> BG
    ORCH --> ML
    ORCH --> AU
    ORCH --> BE

    HR --> WEB_SEARCH
    HR --> DOC_INTEL
    HW --> WEB_SEARCH
    SK --> FILE_SEARCH
    BG --> WEB_SEARCH
    ML --> WEB_SEARCH
    ML --> MINDESTLOHN_DB
    AU --> WEB_SEARCH
    AU --> FILE_SEARCH
    BE --> FILE_SEARCH

    FILE_SEARCH --> VS_TARIF
    FILE_SEARCH --> VS_ANLAGE
    FILE_SEARCH --> VS_AUSLAND

    ORCH --> OTEL
    OTEL --> APPINS
```

## 2. Skill-Modellierung — Multi-Agent mit Orchestrator

### Gewählte Option: (c) Multi-Agent-Pattern mit Orchestrator-Agent

**Begründung:**

| Kriterium | (a) Ein Agent + Function Tools | (b) Connected Agents | (c) Multi-Agent mit Orchestrator |
|---|---|---|---|
| Prompt-Isolation | ❌ Ein System-Prompt für alles — wird >10k Tokens | ✅ Jeder Agent hat eigenen System-Prompt | ✅ Jeder Agent hat eigenen System-Prompt |
| Unabhängige Iteration | ❌ Änderung an einem Skill erfordert Gesamt-Retest | ✅ Agents einzeln änderbar | ✅ Agents einzeln änderbar |
| Halluzinations-Kontrolle | ❌ Große Prompts → mehr Drift | ✅ Kurze, fokussierte Prompts | ✅ Kurze, fokussierte Prompts |
| Phasen-Workflow | ❌ Muss komplett im Prompt beschrieben werden | ⚠️ Orchestrierung über Azure-Plattform, wenig Kontrolle | ✅ Orchestrator-Agent steuert Phasen explizit |
| Einzelfrage-Modus | ✅ Trivial — Tool direkt aufrufen | ⚠️ Braucht Routing-Logik | ✅ Orchestrator routet |
| Azure AI Agent Service Support | ✅ Native | ✅ Native (Connected Agents Feature) | ✅ Native (Agent-to-Agent) |
| Copilot-Studio-Parität | ❌ Bricht mit Skill-Architektur | ✅ 1:1 Mapping | ✅ 1:1 Mapping + bessere Kontrolle |

**Architektur-Entscheidung:** Der Orchestrator-Agent wird als Azure AI Agent erstellt und bekommt die 7 Fach-Agents als Connected Agents zugewiesen. Jeder Fach-Agent hat:
- Eigenen System-Prompt (aus `skill_*.md` abgeleitet)
- Eigene Tool-Zuweisungen (Web-Suche, File Search, DB-Zugriff)
- Strukturierten Output über Pydantic-Modelle (erzwungen durch `response_format`)

Der Orchestrator erhält den Phasen-Workflow-Prompt (aus `orchestrator.md`) und delegiert an Sub-Agents.

### Mapping Copilot Studio → Azure AI Agent Service

| Copilot Studio Konzept | Azure AI Agent Service Äquivalent |
|---|---|
| Skill (Topic) | Connected Agent mit eigenem System-Prompt |
| Orchestrator-Prompt | Orchestrator-Agent System-Prompt |
| "Search all websites" | Bing Grounding Tool + Custom HTTP Tool |
| Knowledge (PDFs) | File Search mit Vector Store |
| Dataverse-Tabellen | SQLite-Datenbank (lokal) / Azure SQL (Produktion) |
| Conversation Context | Agent Thread (persistent) |
| Einzelfrage vs. Gesamtprüfung | Orchestrator-Routing im System-Prompt |

## 3. Knowledge-Strategie pro Skill

| Skill | Knowledge-Quellen | Einbindung |
|---|---|---|
| handelsregister | Keine statischen Dokumente — reine Web-Recherche + PDF-Upload | Bing Grounding + Document Intelligence Tool |
| handwerksrecht | HwO-Volltext (gesetze-im-internet.de) | Bing Grounding (Live-Recherche) |
| sozialkasse | Tarifverträge (VTV-Bau, RTV-Dach, VTV-Gerüstbau, RTV-Mal) | **File Search Vector Store** mit 4 Tarifvertragsdokumenten |
| berufsgenossenschaft | DGUV-Branchenzuordnung | Bing Grounding (dguv.de, bg-bau.de) |
| mindestlohn | AEntG-Mindestlohnverordnungen + Tarifverträge | **Mindestlohn-DB** (deterministische Werte) + Bing Grounding (Aktualitätsprüfung) |
| auslandsbezug | Wissensquelle_Unterlagen_Einkauf_Ausland.pdf | **File Search Vector Store** + Bing Grounding |
| bescheinigungen | Anlage 3 (GU-interne Vorlage) | **File Search Vector Store** (Anlage_3.pdf) |

### Vector-Store-Aufteilung

Drei Vector Stores:
1. **vs-tarifvertraege** — VTV-Bau, RTV-Dach, VTV-Gerüstbau, RTV-Mal (für sozialkasse-agent)
2. **vs-compliance-vorlagen** — Anlage 3, Wissensquelle Ausland (für bescheinigungen-agent + auslandsbezug-agent)
3. **vs-mindestlohn-tarife** — Tarifvertragliche Mindestlohn-Abschnitte (für mindestlohn-agent, ergänzend zur DB)

## 4. Web-Recherche-Strategie

### Primär: Bing Grounding Tool (Azure AI Agent Service built-in)

Das Bing Grounding Tool ist im Azure AI Agent Service nativ verfügbar und löst das Copilot-Studio-Problem "Search all websites" mit besserer Kontrolle:

- Jeder Agent erhält das Bing Grounding Tool zugewiesen
- Die System-Prompts enthalten domänenspezifische Such-Anweisungen (welche Domains priorisiert werden)
- Quellen-URLs werden aus den Bing-Ergebnissen extrahiert und im Output als `source_url` zurückgegeben

### Ergänzend: Custom HTTP-Tools für deterministische Quellen

Für Quellen, bei denen Bing unzuverlässig ist oder strukturierte Daten benötigt werden:

| Tool | Zweck | Ziel-URL |
|---|---|---|
| `search_handelsregister` | HR-Suche mit Firmennamen/Nummer | handelsregister.de API (soweit verfügbar) |
| `search_northdata` | Firmenidentifikation, Reverse-Lookup | northdata.de |
| `check_ave_status` | AVE-Allgemeinverbindlichkeit prüfen | bmas.de/ave |

**Entscheidung:** Start mit Bing Grounding. Custom HTTP-Tools nur hinzufügen, wo Bing nachweislich ungenügende Ergebnisse liefert. Die System-Prompts sind so formuliert, dass sie dem Agent explizite Such-Queries vorgeben (z.B. `"AEntG Mindestlohn [Gewerk] aktuell BMAS"`) — das funktioniert mit Bing Grounding zuverlässig.

## 5. Mindestlohn-Datenquelle

### Problem aus dem PoC

Copilot Studio halluziniert bei €-Beträgen. Mindestlöhne müssen deterministisch aus einer Datenquelle kommen, niemals aus LLM-Generierung.

### Lösung: Lokale SQLite-Datenbank + Repository-Layer

**Phase 1 (MVP):** SQLite-Datei im Repo (`data/mindestlohn.db`), versioniert über Git.
**Phase 2 (Produktion):** Migration zu Azure SQL oder Cosmos DB.

### Schema

```sql
CREATE TABLE branchen_mindestlohn (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    gewerk TEXT NOT NULL,                    -- z.B. "Dachdeckerhandwerk"
    regelung TEXT NOT NULL,                  -- "AEntG" oder "MiLoG"
    tarifvertrag TEXT,                       -- z.B. "TV Mindestlohn Dach"
    lohngruppe TEXT NOT NULL,               -- z.B. "Lohngruppe 1 (Helfer)"
    betrag_euro_pro_stunde REAL NOT NULL,   -- z.B. 14.80
    region TEXT DEFAULT 'bundesweit',        -- "bundesweit", "West", "Ost", "Berlin"
    gueltig_ab DATE NOT NULL,
    gueltig_bis DATE,                        -- NULL = aktuell gültig
    ave_status TEXT,                         -- "allgemeinverbindlich" / NULL
    ave_datum DATE,
    quelle_url TEXT NOT NULL,
    erfasst_am DATE NOT NULL,
    erfasst_von TEXT NOT NULL                -- wer hat den Wert eingepflegt
);

CREATE TABLE milog (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    betrag_euro_pro_stunde REAL NOT NULL,
    gueltig_ab DATE NOT NULL,
    gueltig_bis DATE,
    quelle_url TEXT NOT NULL,
    erfasst_am DATE NOT NULL
);

CREATE INDEX idx_mindestlohn_gewerk ON branchen_mindestlohn(gewerk);
CREATE INDEX idx_mindestlohn_gueltig ON branchen_mindestlohn(gueltig_ab, gueltig_bis);
```

### Pflegeprozess

1. Mindestlohn-Daten werden manuell gepflegt (CSV-Import oder Admin-Endpoint)
2. Jeder Datensatz hat `quelle_url`, `erfasst_am`, `erfasst_von` für Nachvollziehbarkeit
3. Das Tool `get_mindestlohn(gewerk, stichtag)` fragt die DB ab und gibt nur Werte mit Quelle zurück
4. Wenn kein DB-Eintrag für ein Gewerk existiert → Tool gibt `{"found": false}` zurück → Agent darf **nicht** selbst schätzen, sondern muss "nicht in Datenbank hinterlegt" ausgeben

### Seed-Daten (aus den Tarifverträgen im Repo bekannt)

Gewerke mit AEntG-Mindestlohn: Bauhauptgewerbe, Dachdeckerhandwerk, Maler-/Lackiererhandwerk, Gerüstbau, Gebäudereinigung, Elektrohandwerk (teilweise), Pflegebranche (nicht Bau).

Gewerke ohne AEntG-Mindestlohn (→ MiLoG): Sanitär-Installation, Tischler, Schlosser, etc.

## 6. CD-Auszug-Verarbeitung mit Document Intelligence

### Problem aus dem PoC

Copilot Studio kann PDFs nicht zuverlässig parsen. Besonders chronologische Handelsregisterauszüge (CD) haben komplexe Tabellenstrukturen mit durchgestrichenem Text, Spalten-Querverweisen und mehrfach aktiven Einträgen.

### Lösung: Azure Document Intelligence

```
PDF Upload → Document Intelligence (prebuilt-layout) → Strukturierter Text → handelsregister-agent
```

**Modell:** `prebuilt-layout` (erkennt Tabellen, Spalten, Text-Markierungen)

**Ablauf:**
1. User lädt PDF über `/upload-hr-auszug` hoch
2. FastAPI-Endpoint sendet an Document Intelligence
3. Ergebnis: strukturierter Markdown mit erkannten Tabellen
4. Der extrahierte Text wird als User-Message an den handelsregister-agent übergeben
5. Agent wendet die CD/AD/HD-Logik aus dem Skill-Prompt an

**Tool-Funktion:**
```python
async def parse_hr_auszug(pdf_bytes: bytes) -> HRAuszugParseResult:
    """Parst HR-Auszug PDF via Azure Document Intelligence."""
    # → Rückgabe: extrahierter Text + erkannte Tabellen + Auszugstyp-Indikator
```

**Verbesserung gegenüber Copilot Studio:**
- Tabellenerkennung statt Freitext-Parsing
- Durchgestrichener Text wird von Document Intelligence als solcher erkannt (Layout-Analyse)
- Strukturierter Output ermöglicht dem Agent präzisere CD-Filterung

## 7. Projektstruktur

```
azure-agent/
├── pyproject.toml
├── .env.example
├── README.md
├── MIGRATION_NOTES.md
├── TEST_CASES.md
│
├── data/
│   ├── mindestlohn.db              # SQLite Seed-Datenbank
│   ├── seed_mindestlohn.csv        # Seed-Daten für Import
│   └── knowledge/                  # Dateien für Vector Stores
│       ├── tarifvertraege/
│       │   ├── vtv_bau.md
│       │   ├── rtv_dach.md
│       │   ├── vtv_geruestbau.md
│       │   └── rtv_maler.md
│       ├── compliance_vorlagen/
│       │   ├── anlage_3.pdf
│       │   └── wissensquelle_ausland.pdf
│       └── mindestlohn_tarife/
│
├── src/
│   └── nu_compliance/
│       ├── __init__.py
│       ├── config.py                # pydantic-settings, .env Parsing
│       ├── main.py                  # FastAPI App
│       │
│       ├── models/                  # Pydantic-Models für Skill-Outputs
│       │   ├── __init__.py
│       │   ├── handelsregister.py
│       │   ├── handwerksrecht.py
│       │   ├── sozialkasse.py
│       │   ├── berufsgenossenschaft.py
│       │   ├── mindestlohn.py
│       │   ├── auslandsbezug.py
│       │   ├── bescheinigungen.py
│       │   └── common.py            # Gemeinsame Felder (source_url, as_of_date)
│       │
│       ├── agents/                  # Agent-Definitionen + Prompts
│       │   ├── __init__.py
│       │   ├── orchestrator.py      # Orchestrator-Agent Setup
│       │   ├── registry.py          # Agent-Registrierung bei Azure
│       │   └── prompts/             # System-Prompts als .txt
│       │       ├── orchestrator.txt
│       │       ├── handelsregister.txt
│       │       ├── handwerksrecht.txt
│       │       ├── sozialkasse.txt
│       │       ├── berufsgenossenschaft.txt
│       │       ├── mindestlohn.txt
│       │       ├── auslandsbezug.txt
│       │       └── bescheinigungen.txt
│       │
│       ├── tools/                   # Tool-Funktionen pro Skill
│       │   ├── __init__.py
│       │   ├── web_search.py        # Bing Grounding Wrapper
│       │   ├── document_intelligence.py  # HR-Auszug Parser
│       │   ├── mindestlohn_db.py    # SQLite Repository
│       │   └── knowledge.py         # Vector Store Management
│       │
│       ├── api/                     # FastAPI Endpoints
│       │   ├── __init__.py
│       │   ├── chat.py              # POST /chat
│       │   ├── upload.py            # POST /upload-hr-auszug
│       │   └── health.py            # GET /health
│       │
│       └── observability/           # Logging + Tracing
│           ├── __init__.py
│           └── telemetry.py         # OpenTelemetry + App Insights Setup
│
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── test_models.py
    ├── test_mindestlohn_db.py
    ├── test_document_intelligence.py
    ├── integration/
    │   ├── __init__.py
    │   ├── test_case_01_dachdecker.py
    │   ├── test_case_02_maler_inland.py
    │   └── test_case_03_polnischer_nu.py
    └── fixtures/
        └── sample_hr_auszug.pdf
```

## 8. Azure-Ressourcen

### Naming-Konvention

`{prefix}-{resource}-{env}` mit Prefix `nucompliance`

### Region: **West Europe** (westeurope)

Begründung: Nähe zu Deutschland, Azure AI Services verfügbar, DSGVO-konform.

### Ressourcen-Liste

| # | Ressource | Azure-Typ | Name | Zweck | Geschätzte Kosten |
|---|---|---|---|---|---|
| 1 | Resource Group | Microsoft.Resources | `rg-nucompliance-dev` | Container für alle Ressourcen | kostenlos |
| 2 | AI Foundry Hub | Microsoft.MachineLearningServices/workspaces | `aih-nucompliance-dev` | Azure AI Foundry Hub | kostenlos (Pay-per-use) |
| 3 | AI Foundry Project | Microsoft.MachineLearningServices/workspaces | `aip-nucompliance-dev` | Projekt innerhalb Hub | kostenlos |
| 4 | Azure OpenAI Service | Microsoft.CognitiveServices/accounts | `aoai-nucompliance-dev` | GPT-4o für Agents | ~$0.005/1k Input-Tokens |
| 5 | AI Agent Service | (Teil von AI Foundry) | — | Agent-Runtime, Threads, Vector Stores | Pay-per-use |
| 6 | Bing Search Resource | Microsoft.Bing/accounts | `bing-nucompliance-dev` | Bing Grounding für Web-Recherche | ~$3/1k Transactions (S1) |
| 7 | Document Intelligence | Microsoft.CognitiveServices/accounts | `di-nucompliance-dev` | PDF-Parsing (HR-Auszüge) | ~$1.50/1k Pages (S0) |
| 8 | Storage Account | Microsoft.Storage/storageAccounts | `stnucompliancedev` | Blob Storage für Uploads + Agent-Dateien | ~$0.02/GB/Monat |
| 9 | Application Insights | Microsoft.Insights/components | `appi-nucompliance-dev` | Observability, Traces, Logs | ~$2.30/GB Ingestion |
| 10 | Key Vault | Microsoft.KeyVault/vaults | `kv-nucompliance-dev` | Secrets (API Keys, Connection Strings) | kostenlos (Standard) |
| 11 | App Service Plan | Microsoft.Web/serverfarms | `asp-nucompliance-dev` | Hosting FastAPI (später) | ab ~$13/Monat (B1) |
| 12 | App Service | Microsoft.Web/sites | `app-nucompliance-dev` | FastAPI Deployment (später) | Teil von App Service Plan |

### Manuelle Schritte vor Code-Start

1. Resource Group anlegen
2. AI Foundry Hub + Project anlegen (Portal oder CLI)
3. Azure OpenAI Deployment erstellen: `gpt-4o` (oder `gpt-4.1`) im AI Foundry Project
4. Bing Search Resource anlegen und Connection in AI Foundry herstellen
5. Document Intelligence Resource anlegen
6. Storage Account anlegen
7. Application Insights anlegen
8. Key Vault anlegen, Managed Identity des App Service berechtigen
9. `.env` mit Connection-Strings befüllen

## 9. Risiken und offene Entscheidungen

### Offene Entscheidungen (brauche dein Input)

| # | Entscheidung | Optionen | Empfehlung |
|---|---|---|---|
| E1 | **GPT-Modell** | GPT-4o vs. GPT-4.1 vs. GPT-4o-mini | GPT-4o — bestes Preis-Leistungs-Verhältnis für komplexe deutsche Rechtstexte |
| E2 | **Mindestlohn-DB in Produktion** | SQLite (im Container) vs. Azure SQL vs. Cosmos DB | SQLite für MVP, Azure SQL für Produktion (relationale Daten, einfache Queries) |
| E3 | **Wissensquelle Ausland PDF** | Hast du diese Datei? Sie wird im auslandsbezug-Skill referenziert, fehlt aber im Repo | Bitte nachliefern oder als "noch nicht migriert" markieren |
| E4 | **Agent_Praesentation.pdf** | Enthält 10 Testfälle aus dem PoC — Datei nicht lesbar im Repo. Kannst du die 10 Testfälle als Text liefern? | Brauche diese für TEST_CASES.md |
| E5 | **Thread-Persistenz** | Sollen Chat-Verläufe gespeichert werden? | Ja — Azure AI Agent Service Threads sind per Default persistent. Für MVP reicht die eingebaute Thread-Storage. |
| E6 | **Auth für API** | API Key vs. Azure AD Token vs. Keine (MVP) | Keine Auth für lokale Entwicklung, Azure AD für Produktion |

### Risiken

| # | Risiko | Wahrscheinlichkeit | Impact | Mitigation |
|---|---|---|---|---|
| R1 | Bing Grounding liefert für deutsche Behörden-Seiten (handelsregister.de, bmas.de) ungenügende Ergebnisse | Mittel | Hoch | Fallback: Custom HTTP-Tools mit direktem URL-Fetch. System-Prompts geben explizite Such-Queries vor. |
| R2 | Document Intelligence erkennt durchgestrichenen Text in CD-Auszügen nicht zuverlässig | Mittel | Mittel | Fallback: AD-Auszug empfehlen (wie im PoC). Layout-Modell hat gute Tabellenerkennung, aber durchgestrichener Text ist ein Edge Case. |
| R3 | Connected Agents Feature in Azure AI Agent Service ist Preview und API kann sich ändern | Mittel | Hoch | Abstraktions-Layer in `agents/registry.py`. Bei Breaking Changes nur dort anpassen. |
| R4 | Mindestlohn-Daten veralten, weil niemand die DB pflegt | Hoch | Hoch | Tool gibt `erfasst_am` im Output aus. Agent-Prompt enthält Pflicht, bei veralteten Daten (>6 Monate) zu warnen. Langfristig: Admin-UI oder automatisierter Scraper. |
| R5 | Azure AI Agent Service Quotas / Rate Limits bei Gesamtprüfung (7 Agent-Aufrufe) | Niedrig | Mittel | Sequential statt parallel in Phase 2/3. Retry-Logik mit Exponential Backoff. |
| R6 | Kosten laufen aus dem Ruder bei vielen Bing-Grounding-Calls pro Gesamtprüfung | Mittel | Mittel | Monitoring über Application Insights. Budget-Alerts auf Resource Group. Caching von Recherche-Ergebnissen pro Session. |

## 10. Implementierungs-Reihenfolge

### Sprint 1: Grundgerüst (Tag 1)
1. Projektstruktur aufsetzen (`pyproject.toml`, `.env.example`, `README.md`)
2. Konfiguration (`config.py` mit pydantic-settings)
3. Pydantic-Models für alle 7 Skill-Outputs
4. FastAPI-Shell mit `/health` Endpoint

### Sprint 2: Daten + Tools (Tag 2)
5. Mindestlohn-DB: Schema, Seed-Daten, Repository-Layer (`mindestlohn_db.py`)
6. Document Intelligence Tool (`document_intelligence.py`)
7. Knowledge-Dateien in `data/knowledge/` organisieren

### Sprint 3: Agents (Tag 3)
8. Azure Client Setup + Auth (`config.py` erweitern)
9. System-Prompts für alle 7 Agents + Orchestrator (aus Skill-MDs ableiten, für Azure AI Agent Service anpassen)
10. Agent-Registry: Agents bei Azure registrieren, Vector Stores erstellen, Tools zuweisen
11. Orchestrator mit Phasen-Workflow

### Sprint 4: API + Integration (Tag 4)
12. `/chat` Endpoint (Einzelfrage + Gesamtprüfung)
13. `/upload-hr-auszug` Endpoint
14. OpenTelemetry + Application Insights Integration

### Sprint 5: Tests + Doku (Tag 5)
15. Unit-Tests für Tool-Funktionen (Mindestlohn-DB, Models)
16. `TEST_CASES.md` mit 10 Testfällen
17. Integration-Tests für erste 3 Cases
18. `MIGRATION_NOTES.md`
19. `README.md` mit Setup-Anleitung

---

## Zusammenfassung der Kern-Entscheidungen

| Aspekt | Entscheidung |
|---|---|
| Agent-Architektur | Multi-Agent mit Orchestrator (Connected Agents) |
| Knowledge | File Search Vector Stores (3 Stores) |
| Web-Recherche | Bing Grounding (built-in) + Custom Tools als Fallback |
| Mindestlohn | SQLite-Datenbank mit deterministischem Tool-Zugriff |
| PDF-Parsing | Azure Document Intelligence (prebuilt-layout) |
| Structured Output | Pydantic-Models mit `response_format` pro Agent |
| Observability | OpenTelemetry → Application Insights |
| Auth | DefaultAzureCredential / Managed Identity |
| Hosting | FastAPI auf App Service / Container Apps (später) |
