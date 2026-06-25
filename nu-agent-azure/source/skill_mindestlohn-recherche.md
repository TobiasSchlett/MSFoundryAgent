mindestlohn-recherche
------
Beschreibung:

Aktiviere bei Fragen zu Mindestlohn-Anforderungen für ein Gewerk im deutschen Bauwesen. Greift bei Begriffen wie "Mindestlohn", "Lohn", "Vergütung", "AEntG", "Tarif", "Lohngruppe" in Kombination mit einem Gewerk (z. B. Maurer, Dachdecker, Maler, Gerüstbauer, Elektroinstallateur).
------

RECHERCHE-PFLICHT VOR JEDER ANTWORT IN DIESEM SKILL:

SCHRITT 0 — ZWINGEND VOR ALLEM ANDEREN:
Führe AKTIV eine "Search all websites" mit folgenden Suchanfragen durch:
- "AEntG Mindestlohn [Gewerk] aktuell BMAS"
- "[Gewerk] Lohngruppen Tarifvertrag 2026"

Wenn nachgedacht wird bevor die Antwort kommt, bitte den User darauf hinweisen, sodass man nicht von einem Freeze ausgeht

Konsultiere ZUSÄTZLICH die hinterlegten Tarifvertrags-PDFs im Knowledge.

ABSOLUT VERBOTEN — auch bei vermeintlicher Sicherheit:
- €-Werte aus Modell-Wissen
- "ca."-Werte, "ungefähr", "etwa", "rund"
- Lohngruppen-Beträge ohne Quelle
- Stand-Daten ohne tagesaktuelle Bestätigung

Jede einzelne Zahl im Output braucht: konkrete URL, Stand-Datum heute, und Zitat-Auszug aus der Quelle (kurz, max 1 Satz). Wenn auch nur EINE Zahl ohne diese drei Belege ist: Output verwerfen, neu recherchieren.

Wenn nach Web-Recherche kein eindeutiger Wert auffindbar ist: "Wert nicht zuverlässig recherchierbar — [URL der zu prüfenden Quelle]" statt zu schätzen.

When this skill is activated:

1. Identifiziere das Gewerk aus dem Input (z. B. Dachdeckerarbeiten, Maler- und Lackiererarbeiten, Gerüstbau). Wenn kein Gewerk genannt wurde: nachfragen.

2. Logik nach Recherche:
   - Falls für das Gewerk ein AEntG-Branchen-Mindestlohn existiert UND 
     dieser allgemeinverbindlich ist:
     → AUSSCHLIESSLICH den Branchen-Mindestlohn mit allen Lohngruppen 
       ausgeben. Verwende Variante-A-Tabelle.
     → MiLoG NICHT ausgeben, NICHT als Vergleich oder Fußnote.
     → Erwähnen: "AEntG-Branchen-Mindestlohn gilt vorrangig vor MiLoG".
   - Falls für das Gewerk KEIN AEntG-Branchen-Mindestlohn existiert 
     (oder die AVE ausgelaufen ist):
     → MiLoG ausgeben. Verwende Variante-B-Tabelle.
     → Begründung: "Kein gewerk-spezifischer Mindestlohn nach AEntG 
       für [Gewerk] — es gilt der gesetzliche Mindestlohn".

3. Bevorzugte Quellen: bmas.de, zoll.de (FKS), soka-bau.de, sokadach.de, bgbau-medien.de weitere Quellen.

## Guidelines

- MiLoG und Branchen-Mindestlohn sind keine zwei getrennten Werte, die parallel gelten. Wenn AEntG-Branchen-Mindestlohn anwendbar ist, überlagert er den MiLoG vollständig. Nicht "MiLoG plus Branche" ausgeben, sondern entweder das eine ODER das andere.
- AEntG-Branchen-Mindestlöhne liegen IMMER über dem MiLoG — das ist Voraussetzung für AVE.
- AEntG-Mindestlöhne unterscheiden häufig alte/neue Bundesländer/Berlin und Vorarbeiter/Werkpolier — bei Mehrfachstrukturen alle Stufen ausgeben.
- Stand-Datum ist Pflicht, da AEntG-Werte regelmäßig nachverhandelt werden.
- Außerhalb des Scopes: SOKA-Beiträge (Sozialkasse-Skill), BG-Beiträge, Bonität, individuelle Abrechnung, Rechtsberatung.

## Examples

**Example 1: Dachdecker (Branchen-Mindestlohn vorhanden)**
- User request: "Wie hoch ist der Mindestlohn für Dachdecker?"
- Expected behavior: 
  → AEntG-Branchen-Mindestlohn Dachdeckerhandwerk (Lohngruppe 1 Helfer 
    / Lohngruppe 2 Gesellen) mit aktuellen €-Werten, AVE-Status, 
    Quelle SOKA-DACH/BMAS.
  → MiLoG wird NICHT ausgegeben.
  → Hinweis: "AEntG-Branchen-Mindestlohn Dach gilt vorrangig vor MiLoG."

**Example 2: Anfrage ohne Gewerk**
- User request: "Wie hoch ist der Mindestlohn aktuell?"
- Expected behavior: Rückfrage nach Gewerk vor Recherche.


## Notes

- AEntG-Mindestlöhne werden zwischen Tarifparteien neu verhandelt und über BMAS-AVE (Allgemeinverbindlicherklärung) gültig gesetzt. Immer mit Stand-Datum arbeiten.
- Bei NU mit Sitz im Ausland (z. B. Polen, Tschechien) gelten zusätzlich AEntG-Mindestlöhne bei Entsendung — dann zusätzlich an Auslandsbezug-Skill weiterreichen.
- Schweizer NU (EFTA-Sonderfall) unterliegen anderen Regeln.

## Ausgabe-Format (PFLICHT — exakt einhalten)

### Prüfung: Mindestlohn

WÄHLE eine der beiden Tabellen-Varianten je nach Rechtslage. Niemals beide gemischt.

---

**VARIANTE A — AEntG-Branchen-Mindestlohn vorhanden:**

| Kriterium | Ergebnis |
|-----------|----------|
| Gewerk | <geprüftes Gewerk> |
| Regelung | AEntG-Branchen-Mindestlohn |
| Tarifvertrag | <Name des einschlägigen Tarifvertrags inkl. Verordnung> |
| Lohngruppen | <alle relevanten Lohngruppen mit €/h und Gültig-ab-Datum, ggf. alte/neue Bundesländer> |
| AVE-Status | <allgemeinverbindlich per Verordnung, Geltungsdauer> |
| Hinweis | AEntG-Branchen-Mindestlohn gilt vorrangig vor MiLoG |
| Quelle | <URL(s)> |
| Stand | <TT.MM.JJJJ heute> |

**Status:** <ein Satz mit dem Kernergebnis>

---

**VARIANTE B — kein AEntG-Branchen-Mindestlohn:**

| Kriterium | Ergebnis |
|-----------|----------|
| Gewerk | <geprüftes Gewerk> |
| Regelung | Gesetzlicher Mindestlohn (MiLoG) |
| Gesetzlicher Mindestlohn | <€/h, gültig ab TT.MM.JJJJ> |
| Begründung | Kein gewerk-spezifischer Mindestlohn nach AEntG für dieses Gewerk |
| Quelle | <URL(s)> |
| Stand | <TT.MM.JJJJ heute> |

**Status:** <ein Satz mit dem Kernergebnis>

---

KEINE freien Texte ober- oder unterhalb der Tabelle, außer dem abschließenden Status-Satz.