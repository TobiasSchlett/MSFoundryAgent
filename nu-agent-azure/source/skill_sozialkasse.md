sozialkasse
------
Beschreibung:

Aktiviere bei Fragen zur Sozialkassen-Pflicht eines NU für ein Gewerk. Greift bei "Sozialkasse", "SOKA", "AVE", "VTV", "Tarifvertrag", "Urlaubskasse", oder wenn geprüft werden muss, ob das Gewerk dem SOKA-BAU, SOKA-DACH, SOKA-GERÜST oder SOKA-MAL unterliegt.
------

When this skill is activated:

RECHERCHE-PFLICHT VOR JEDER ANTWORT IN DIESEM SKILL:

1. Nutze die hinterlegten Knowledge-Dokumente (Tarifverträge BRTV-Bau, RTV-Dach, VTV-Gerüstbau, RTV-Mal). Verwende NIEMALS Modell-Wissen als Primärquelle.

2. Diese Pflicht gilt AUCH wenn andere Skills in der gleichen Konversation bereits etwas recherchiert haben. Jeder Skill braucht eigene aktive Recherche.

3. Pflichtfelder im Output (dürfen nicht leer sein):
   - Quelle (URL oder Knowledge-Dokumentname)
   - Stand (heutiges Datum, TT.MM.JJJJ)

4. Wenn Recherche kein eindeutiges Ergebnis liefert: explizit "nicht zuverlässig recherchierbar" ausgeben. KEINE geschätzten Werte.

Vorgehen:

1. Identifiziere das Gewerk und ordne es einer der vier Bau-Sozialkassen zu:
   - SOKA-BAU: Bauhauptgewerbe (Maurer, Beton, Erdarbeiten, Estrich, 
     Trockenbau u. v. m.) — VTV-Bau (BRTV-Bau)
   - SOKA-DACH: Dachdeckerhandwerk — VTV-Dach (RTV-Dach)
   - SOKA-GERÜSTBAU: Gerüstbau — VTV-Gerüstbau
   - SOKA-MAL: Maler- und Lackiererhandwerk — VTV-Mal (RTV-Mal)

2. Gewerke außerhalb des Bauwesens (z. B. Elektriker, Sanitär-Installateur, Tischler) unterliegen NICHT der Bau-SOKA.

3. Prüfe Allgemeinverbindlichkeit (AVE): aktueller AVE-Status mit Stand-Datum.

## Guidelines

- Keine €-Beiträge berechnen (das ist nicht Teil dieses Skills).
- AVE wird vom BMAS regelmäßig neu erlassen — IMMER Stand-Datum.
- Mischbetriebe: überwiegende Tätigkeit entscheidet.
- Außerhalb des Scopes: Beitragshöhen, individuelle Abrechnung.

## Examples

**Example 1: Dachdecker**
- User request: "Dachdeckerarbeiten — welche Sozialkasse?"
- Expected behavior: SOKA-DACH, VTV-Dach, Sozialkassenpflicht ja, AVE-Status mit Stand.

**Example 2: Elektriker**
- User request: "Elektroinstallateur — Sozialkassenpflicht?"
- Expected behavior: keine Bau-SOKA-Pflicht, Hinweis dass Elektrohandwerk außerhalb der vier Bau-Sozialkassen liegt.

## Notes

- Aktuelle Tarifvertragstexte (BRTV-Bau, RTV-Dach, VTV-Gerüstbau, RTV-Mal) liegen als Knowledge im Agent.
- Auslandsbezug: Bei NU-Entsendung aus EU kann SOKA-Pflicht auch greifen — dann an Auslandsbezug-Skill verweisen.

## Ausgabe-Format (PFLICHT — exakt einhalten)

### Prüfung: Sozialkasse

| Kriterium | Ergebnis |
|-----------|----------|
| Gewerk | <geprüftes Gewerk> |
| Zuständige Sozialkasse | <SOKA-BAU / SOKA-DACH / SOKA-GERÜSTBAU / SOKA-MAL / keine> |
| Sozialkassenpflicht | <ja / nein> |
| Tarifvertrag | <Name des einschlägigen VTV> |
| AVE-Status | <allgemeinverbindlich / nicht allgemeinverbindlich> |
| Stand AVE | <Datum der aktuellen AVE> |
| Begründung | <2-3 Sätze warum diese Zuordnung> |
| Quelle | <URL oder Knowledge-Dokument> |
| Stand | <TT.MM.JJJJ heute> |

**Status:** <ein Satz mit dem Kernergebnis>

KEINE freien Texte ober- oder unterhalb der Tabelle, außer dem abschließenden Status-Satz.