# Migrationsbericht: Copilot Studio → Azure AI Foundry

## Was besser ist

### 1. Halluzinations-Kontrolle bei Mindestlöhnen
- **Copilot Studio:** LLM generiert €-Beträge frei, trotz Recherche-Pflicht-Prompts regelmäßig falsche Werte.
- **Azure AI Foundry:** Mindestlöhne kommen ausschließlich aus der SQLite-Datenbank. Das `get_mindestlohn`-Tool liefert deterministische Werte mit Quell-URL. Der Agent darf keine eigenen €-Werte generieren.

### 2. PDF-Verarbeitung (HR-Auszüge)
- **Copilot Studio:** Unzuverlässiges PDF-Parsing, besonders bei CD-Auszügen mit Tabellenstrukturen und durchgestrichenem Text. PoC-Testfall 9 war "schlecht".
- **Azure AI Foundry:** Azure Document Intelligence (`prebuilt-layout`) erkennt Tabellen und Layout-Strukturen. Extrahierter Text wird an den Agent übergeben, der die CD/AD/HD-Logik anwendet.

### 3. Versionskontrolle
- **Copilot Studio:** Keine Versionskontrolle für Prompts und Skill-Definitionen. Änderungen nur im Portal.
- **Azure AI Foundry:** Alle System-Prompts liegen als `.txt`-Dateien im Git-Repo. Skill-Logik ist Python-Code. Änderungen über PRs nachvollziehbar.

### 4. Strukturierte Outputs
- **Copilot Studio:** Freitext-Antworten, Format-Disziplin nur über Prompt-Engineering.
- **Azure AI Foundry:** Pydantic-Models erzwingen Schema-Konformität. Jeder Skill-Output hat garantiert `source_url` und `as_of_date`.

### 5. Prompt-Isolation
- **Copilot Studio:** Single-Agent mit 7 Skills, alle Skills im selben Kontext → Prompt-Drift bei langem Kontext.
- **Azure AI Foundry:** Multi-Agent-Pattern, jeder Fach-Agent hat eigenen fokussierten System-Prompt. Kein Cross-Contamination zwischen Skills.

### 6. Web-Recherche
- **Copilot Studio:** "Search all websites" unzuverlässig, keine Kontrolle über durchsuchte Quellen.
- **Azure AI Foundry:** Bing Grounding mit domänenspezifischen Such-Anweisungen. Custom HTTP-Tools als Fallback für spezifische Behörden-Seiten möglich.

## Was anders ist

### 1. Architektur-Pattern
- **Copilot Studio:** Single-Agent mit Skills (Topics) als integrierte Bestandteile.
- **Azure AI Foundry:** Multi-Agent mit Orchestrator. Jeder Skill ist ein eigenständiger Agent mit eigener Konfiguration.

### 2. Deployment
- **Copilot Studio:** Fully managed, kein Code, kein Deployment.
- **Azure AI Foundry:** Python-Projekt, FastAPI, muss als App Service oder Container App deployed werden. Mehr Kontrolle, aber mehr Verantwortung.

### 3. Knowledge-Einbindung
- **Copilot Studio:** Knowledge direkt im Agent hochgeladen, intransparente Verarbeitung.
- **Azure AI Foundry:** Explizite Vector Stores, zugewiesen an spezifische Agents. Tarifverträge nur für den Sozialkasse-Agent, Anlage 3 nur für den Bescheinigungs-Agent.

### 4. Conversation State
- **Copilot Studio:** Automatische Konversations-Persistenz.
- **Azure AI Foundry:** Thread-basiert (Azure AI Agent Service Threads). Explizite Thread-Verwaltung nötig.

### 5. Auth
- **Copilot Studio:** Integriert über Microsoft 365.
- **Azure AI Foundry:** Managed Identity / DefaultAzureCredential. API-Auth muss separat konfiguriert werden.

## Was noch offen ist

### 1. Mindestlohn-Datenpflege
Die SQLite-Datenbank enthält Seed-Daten. Langfristig braucht es einen Pflegeprozess:
- Admin-UI oder CSV-Import-Workflow
- Automatische Warnung bei Daten älter als 6 Monate
- Perspektivisch: Scraper für BMAS-Veröffentlichungen

### 2. Bing Grounding für Behörden-Seiten
Noch nicht validiert, ob Bing Grounding für handelsregister.de, bmas.de, dguv.de ausreichende Ergebnisse liefert. Möglicherweise Custom HTTP-Tools nötig.

### 3. Document Intelligence für durchgestrichenen Text
Azure Document Intelligence erkennt Tabellen gut, aber die Erkennung von durchgestrichenem Text (relevant für CD-Auszüge) muss getestet werden. Fallback: AD-Auszug empfehlen.

### 4. Connected Agents Preview
Das Connected Agents Feature in Azure AI Agent Service ist in Preview. API-Änderungen möglich. Der `AgentRegistry`-Layer abstrahiert die SDK-Aufrufe.

### 5. E101 vs. A1 Klarstellung (Testfall 4)
Der Auslandsbezug-Prompt muss klar zwischen A1 (EU, seit 2010) und E101 (Drittstaat-Abkommen, historisch) unterscheiden. Im PoC war die Formulierung "E101 nicht anwendbar" verwirrend.

### 6. Frontend-Integration
Das bestehende HTML-Frontend muss an die FastAPI-Endpoints (`/chat/skill`, `/chat/full-check`, `/upload-hr-auszug`) angebunden werden. Die API-Schnittstelle ist vorbereitet.

### 7. Rate Limiting / Kosten
Keine Kostenkontrolle implementiert. Bei Gesamtprüfung werden 7+ Agent-Aufrufe mit Bing Grounding ausgelöst. Budget-Monitoring über Application Insights empfohlen.
