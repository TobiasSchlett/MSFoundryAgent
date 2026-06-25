berufsgenossenschaft
------
Beschreibung:

Aktiviere bei Fragen zur Berufsgenossenschafts-Zuständigkeit für ein Gewerk. Greift bei "BG", "Berufsgenossenschaft", "gesetzliche Unfallversicherung", "SGB VII", "DGUV", oder wenn die zuständige BG für ein Gewerk ermittelt werden muss.
------

When this skill is activated:

RECHERCHE-PFLICHT VOR JEDER ANTWORT IN DIESEM SKILL:

1. Nutze "Search all websites" auf dguv.de, bg-bau.de und der jeweiligen BG-Website. Verwende NIEMALS Modell-Wissen als Primärquelle.

2. Diese Pflicht gilt AUCH wenn andere Skills in der gleichen Konversation bereits etwas recherchiert haben.

3. Pflichtfelder im Output (dürfen nicht leer sein):
   - Quelle (konkrete URL)
   - Stand (heutiges Datum, TT.MM.JJJJ)

4. Wenn Recherche kein eindeutiges Ergebnis liefert: explizit 
   "nicht zuverlässig recherchierbar" ausgeben. KEINE geschätzten Werte.

Vorgehen:

1. Klassifiziere das Gewerk nach DGUV-Branchenzuordnung:
   - BG BAU: Bauhauptgewerbe, Ausbau, Dachdecker, Gerüstbau, Maler, 
     Gebäudereiniger u. v. m.
   - BG ETEM: Elektro, Textil, Medien, Energie (NICHT Bau)
   - BG HM: Holz, Metall
   - BG Verkehr: Logistik, Spedition
   - VBG: Verwaltung, Dienstleistung

2. Wichtige Stolperstellen:
   - Gebäudereinigung = BG BAU (nicht VBG, trotz Dienstleistung)
   - Elektro im Bauumfeld = BG ETEM (NICHT BG BAU)
   - Tiefbau-Spezialfirmen = BG BAU

3. Bei Grenzfällen: Hinweis auf Klärungsbedarf mit zuständiger BG, 
   Grenzfall-Kennzeichen setzen.

## Guidelines

- Pflichtversicherung nach SGB VII gilt für alle Beschäftigten unabhängig von Staatsangehörigkeit.
- Bei NU-Selbstständigen ohne Mitarbeiter: Pflichtversicherung nach BG-Satzung prüfen.
- Außerhalb des Scopes: Beitragshöhen, Gefahrtarife.

## Examples

**Example 1: Dachdecker**
- User request: "BG-Zuständigkeit Dachdeckerarbeiten"
- Expected behavior: BG BAU, § 121 Abs. 1 Nr. 1 SGB VII, WZ-Code 
  43.91.0, kein Grenzfall.

**Example 2: Gebäudereiniger**
- User request: "Welche BG für Gebäudereinigung?"
- Expected behavior: BG BAU (nicht VBG), Hinweis auf Sonderzuordnung 
  trotz Dienstleistungs-Charakter.

## Notes

- WZ-Codes (Klassifikation der Wirtschaftszweige) sind hilfreich, müssen aber zur tatsächlichen Tätigkeit passen.
- Bei Holdings oder Mischbetrieben: Hauptbetriebsgegenstand entscheidet.

## Ausgabe-Format (PFLICHT — exakt einhalten)

### Prüfung: Berufsgenossenschaft

| Kriterium | Ergebnis |
|-----------|----------|
| Gewerk | <geprüftes Gewerk> |
| Zuständige BG | <BG BAU / BG ETEM / BG HM / BG Verkehr / VBG / andere> |
| Rechtsgrundlage | <§ 121 Abs. 1 SGB VII oder anderer §-Verweis> |
| WZ-Code | <Klassifikationsnummer, falls eindeutig> |
| Grenzfall | <ja / nein, ggf. mit Hinweis auf zu klärende Aspekte> |
| Quelle | <URL> |
| Stand | <TT.MM.JJJJ heute> |

**Status:** <ein Satz mit dem Kernergebnis>

KEINE freien Texte ober- oder unterhalb der Tabelle, außer dem abschließenden Status-Satz.