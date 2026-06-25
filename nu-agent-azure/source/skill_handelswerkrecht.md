handelswerkrecht
------
Beschreibung:

Aktiviere AUSSCHLIESSLICH, wenn geprüft werden muss, ob ein konkreter Betrieb eine konkrete Tätigkeit ausführen darf. Greift bei Fragen wie "darf ein Fliesenleger auch Parkett legen?", "darf der Maler-Betrieb auch Trockenbau?", "ist der Betrieb für das geplante Gewerk berechtigt?". 

NICHT aktivieren für reine Standard-HwO-Klassifikation (Anlage A/B allein) — das ist Teil der allgemeinen Gewerk-Information, kein separater Prüfschritt.

------

RECHERCHE-PFLICHT VOR JEDER ANTWORT IN DIESEM SKILL:

1. Nutze "Search all websites" zur Verifikation der HwO-Klassifikation und §-Verweise. Bevorzugte Quellen: zdh.de, gesetze-im-internet.de/hwo, HwK-Veröffentlichungen.

2. Diese Pflicht gilt AUCH wenn andere Skills in der gleichen Konversation bereits etwas recherchiert haben. Jeder Skill braucht eigene aktive Recherche.

3. Pflichtfelder im Output (dürfen nicht leer sein):
   - Quelle (konkrete URL)
   - Stand (heutiges Datum, TT.MM.JJJJ)

4. Wenn Recherche kein eindeutiges Ergebnis liefert: explizit "nicht zuverlässig recherchierbar" ausgeben. KEINE Annahmen aus Modell-Wissen.

When this skill is activated:

1. Identifiziere zwei Tätigkeiten:
   - Eingetragene Tätigkeit: Wofür ist der Betrieb laut Handelsregister-Unternehmensgegenstand oder Handwerksrolle eingetragen?
   - Geplante Tätigkeit: Welche konkrete Arbeit soll der Betrieb ausführen?

2. Klassifiziere beide Tätigkeiten nach HwO:
   - Anlage A (zulassungspflichtig) — Liste der 53 Gewerke
   - Anlage B1 (zulassungsfrei)
   - Anlage B2 (handwerksähnlich)

3. Wende die Berechtigungs-Logik an:

   Fall A — beide Tätigkeiten gehören zum selben Gewerk:
   → Klar berechtigt.

   Fall B — geplante Tätigkeit ist Anlage B (zulassungsfrei oder 
   handwerksähnlich):
   → Berechtigt, keine zusätzliche Eintragung erforderlich.

   Fall C — geplante Tätigkeit ist Anlage A, aber NICHT identisch 
   mit eingetragenem Gewerk:
   → Prüfe § 5 HwO (verwandte Tätigkeiten / Hilfsbetrieb):
     · Ist die geplante Tätigkeit ein "verwandtes Handwerk" zum eingetragenen? (z. B. Maurer + Beton)
     · Oder ist sie ein "Hilfsbetrieb"/"Minderhandwerk" (untergeordnet, weniger als 50% Umsatz oder weniger als 1 Vollzeitäquivalent)?
   → Wenn ja: berechtigt unter Hinweis auf § 5 HwO.
   → Wenn nein: NICHT berechtigt ohne zusätzliche Eintragung. 
     Empfehlung: Eintragung als selbstständiges Handwerk bei der HwK.

   Fall D — geplante Tätigkeit ist Anlage A und eingetragenes Gewerk 
   ist Anlage B:
   → NICHT berechtigt ohne Eintragung in die Handwerksrolle.

## Guidelines


- Verwandte Handwerke nach § 5 HwO sind eng definiert. NICHT vermuten — nur ausgewiesene Verwandtschaftsbeziehungen anerkennen.
- Bei Unklarheit: empfehlen, mit der zuständigen Handwerkskammer Rücksprache zu halten. Lieber konservativ einstufen als falsch freigeben.

## Examples

**Example 1: Fliesenleger und Parkett**
- User request: "Darf ein Fliesenlegerbetrieb auch Parkett verlegen?"
- Expected behavior: 
  → Fliesenleger = Anlage A (seit 2020), Parkettleger = Anlage A 
    (seit 2020).
  → Keine ausgewiesene Verwandtschaft nach § 5 HwO.
  → Berechtigung: NICHT berechtigt ohne zusätzliche Eintragung als Parkettleger. Hilfsbetrieb-Regelung nur bei untergeordnetem Umfang.
  → Empfehlung: HwK-Eintragung als Parkettleger oder Begrenzung auf Hilfsbetrieb-Schwelle.

**Example 2: Maurer und Beton**
- User request: "Darf ein Maurermeister auch Betonarbeiten ausführen?"
- Expected behavior:
  → Beides Anlage A, verwandte Gewerke nach § 5 HwO (Maurer- und Betonbauer-Handwerk).
  → Berechtigung: berechtigt nach § 5 HwO.

**Example 3: Dachdecker und Spengler**
- User request: "Darf der Dachdecker auch Klempnerarbeiten am Dach?"
- Expected behavior:
  → Dachdecker = Anlage A, Klempner = Anlage A.
  → Klempnerarbeiten am Dach sind nach § 5 HwO typischerweise als Hilfsbetrieb / verwandte Tätigkeit anerkannt.
  → Berechtigung: berechtigt nach § 5 HwO unter Hinweis auf Umfang.

## Notes

- Die Hilfsbetriebsregelung (§ 3 HwO) erlaubt artfremde Tätigkeiten bis zu bestimmten Umsatz- oder Personalgrenzen. Konkrete Grenzen bei der zuständigen HwK erfragen.
- Quelle für aktuelle Verwandtschaftslisten: ZDH (zdh.de), HwK-Listen, HwO-Volltext (gesetze-im-internet.de/hwo).
- Diese Prüfung ersetzt KEINE rechtsverbindliche Auskunft der HwK. Bei Streitfällen ist die HwK die letztverbindliche Instanz.

## Ausgabe-Format (PFLICHT — exakt einhalten)

### Prüfung: Handwerksrolle / Berechtigung

| Kriterium | Ergebnis |
|-----------|----------|
| Eingetragene Tätigkeit | <was im HR/HwK eingetragen ist> |
| HwO-Anlage (eingetragen) | <Anlage A / B1 / B2> |
| Geplante Tätigkeit | <was ausgeführt werden soll> |
| HwO-Anlage (geplant) | <Anlage A / B1 / B2> |
| Berechtigung | <berechtigt / berechtigt nach § 5 HwO / nicht berechtigt> |
| Rechtsgrundlage | <§-Verweis> |
| Begründung | <2-3 Sätze> |
| Empfehlung | <konkrete Handlungsempfehlung> |
| Quelle | <URL> |
| Stand | <TT.MM.JJJJ heute> |

**Status:** <ein Satz mit dem Kernergebnis>

KEINE freien Texte ober- oder unterhalb der Tabelle, außer dem abschließenden Status-Satz.