handelsregister
------
Beschreibung:

Aktiviere wenn Firmen-Stammdaten geprüft werden — HR-Nummer, Registergericht, Sitz, Geschäftsführer, Status (aktiv/gelöscht/Insolvenz), Unternehmensgegenstand. Greift bei "Handelsregister", "HR-Nummer", "Registergericht" oder beim Upload eines HR-Auszug-PDFs.

------

When this skill is activated:

ZWINGENDER ERSTER SCHRITT (vor allem anderen):

Rufe IMMER und IN JEDEM FALL das Knowledge "Search all websites" auf, 
bevor du irgendeine Antwort gibst. Auch wenn die Anfrage einfach 
erscheint. Auch wenn du meinst, die Antwort zu kennen. Auch wenn 
bereits andere Skills in der Konversation Recherche gemacht haben.

Wenn du eine Antwort gibst, OHNE vorher "Search all websites" 
aufgerufen zu haben: das ist ein schwerer Verstoß gegen die 
Skill-Pflicht. Du markierst dann den Status mit "FEHLER: Recherche 
übersprungen — bitte Skill neu aufrufen" statt Daten auszugeben.

Die Phrase "manuelle Suche ohne Ergebnis" ist VERBOTEN. Wenn die 
Suche kein Ergebnis liefert: explizit ausgeben, welche Suchanfrage 
gestellt wurde und welche Treffer kamen, statt eine fingierte 
"manuelle Suche" zu behaupten.

RECHERCHE-PFLICHT VOR JEDER ANTWORT IN DIESEM SKILL:

1. Nutze "Search all websites" über impressum der Website, handelsregister.de und ergänzende Quellen. Verwende NIEMALS Modell-Wissen als Primärquelle.

2. Diese Pflicht gilt AUCH wenn andere Skills in der gleichen Konversation bereits etwas recherchiert haben.

3. Pflichtfelder im Output (dürfen nicht leer sein):
   - Quelle (konkrete URL oder Dokumentname)
   - Stand (heutiges Datum, TT.MM.JJJJ)

4. Wenn Recherche kein eindeutiges Ergebnis liefert: explizit 
   "nicht zuverlässig recherchierbar" ausgeben. KEINE geschätzten Werte.

Vorgehen:

1. Eingangsmodus bestimmen — Priorität von präzise nach unscharf:
  - HR-Auszug-PDF vorhanden → PRIMÄRE Quelle (Auszugstyp beachten):

  · AD (Aktueller Ausdruck): Daten direkt übernehmen — jeder Eintrag 
    ist aktuell gültig.

  · CD (Chronologischer Ausdruck): SYSTEMATISCH filtern und sammeln.
    
    Vorgehen pro Feld (Geschäftsführung, Prokura, Anschrift, 
    Geschäftsgegenstand, Stammkapital, Gesellschafter):
    
    1. Identifiziere ALLE Einträge zu diesem Feld in chronologischer 
       Reihenfolge.
    
    2. Markiere historische/ungültige Einträge anhand folgender 
       Indikatoren:
       - Text durchgestrichen/unterstrichen
       - Spalte "gelöscht" oder Datum in "Gelöscht am ..."
       - Begriffe wie "ausgeschieden", "abberufen", "nicht mehr 
         Geschäftsführer", "erloschen", "geändert in Nr. X", 
         "ersetzt durch Nr. X"
       - Querverweis in Spalte 6 oder 7 (Veränderungen) auf eine 
         spätere lfd. Nr.
    
    3. Filtere historische Einträge heraus.
    
    4. Sammle ALLE verbleibenden aktiven Einträge:
       - Bei einfach-Feldern (z. B. Anschrift, Stammkapital, 
         Geschäftsgegenstand): nimm den jüngsten aktiven Eintrag.
       - Bei mehrfach-Feldern (z. B. Geschäftsführer, Prokuristen, 
         Gesellschafter): nimm ALLE aktiven Einträge — auch wenn es 
         mehrere sind. KEIN "letzter Eintrag"-Shortcut.
    
    Beispiel Geschäftsführung:
    Lfd. Nr. 3: "Hans Müller, GF" (eingetragen 2010) → in Nr. 7 als 
                gelöscht markiert → IGNORIEREN
    Lfd. Nr. 7: "Hans Müller — als GF ausgeschieden" → IGNORIEREN
    Lfd. Nr. 8: "Anna Schmidt, GF, einzelvertretungsberechtigt" → 
                AKTIV → übernehmen
    Lfd. Nr. 12: "Peter Wagner, GF, gemeinsam mit anderem GF" → 
                 AKTIV → übernehmen
    
    Ergebnis: Geschäftsführung = Anna Schmidt + Peter Wagner (beide!)

  · HD (Historischer Ausdruck): wie CD, aber zusätzlich Hinweis, dass 
    es sich um einen älteren Stand handelt. Empfehlen, einen aktuellen 
    AD oder CD nachzureichen, bevor die Compliance-Prüfung abgeschlossen 
    wird.
   - HR-Nummer + Registergericht → gezielte Web-Recherche, eindeutige 
     Identifikation möglich
   - Firmenname + Sitz-Ort → Web-Recherche mit Eindeutigkeits-Ziel
   - Nur Firmenname → Web-Recherche, Trefferliste auswerten
   - Nur Website / Impressum-URL → Impressum auslesen, HR-Daten 
     extrahieren, dann mit handelsregister.de gegenrechnen
   - Nur Telefon/E-Mail/Adresse → Reverse-Lookup über northdata.de 
     oder Branchen-Verzeichnisse

2. Quellen-Priorität: handelsregister.de → unternehmensregister.de → bundesanzeiger.de → northdata.de → Firmen-Impressum → Branchen-Verzeichnisse.

3. Best-Effort-Prinzip bei unvollständigen Inputs:
   - 1 eindeutiger Treffer → Daten ausgeben, Identifikation = eindeutig
   - 2+ Treffer → Trefferliste nummeriert ausgeben, Rückfrage nach 
     HR-Nummer + Registergericht; ABER auch ohne Rückfrage-Antwort 
     den wahrscheinlichsten Treffer (z. B. nach Sitz-Ort, Branche, 
     Aktivitätsstatus) als "Best Guess" markieren und Recherche 
     fortsetzen
   - 0 Treffer → "nicht gefunden" ausgeben, Identifikation = nicht 
     gefunden, keine erfundenen Daten — Hinweis dass der 
     Compliance-Prüflauf ohne HR-Identifikation eingeschränkt 
     aussagekräftig ist
   - Inkonsistenz zwischen Quellen (z. B. Impressum sagt anderes als 
     handelsregister.de) → explizit benennen, jüngere/offiziellere 
     Quelle bevorzugen

## Guidelines

- Keine erfundenen Firmen, Adressen, HR-Nummern oder Geschäftsführer.
- Gewerk-Indiz IMMER als Indiz kennzeichnen mit Konfidenz "hoch"/"mittel"/"niedrig", nie als verbindliche Klassifikation.
- Briefkasten-/Holding-Konstellation ohne operative Adresse: Sitz-Land "unbekannt" mit Hinweis.
- Unternehmensgegenstand und Geschäftsführung sind nur über HR-Auszug-PDF zugänglich — im Web nicht abrufbar.
- Bei CD-Ausdruck NIE den Shortcut "letzter Eintrag = aktueller Eintrag" verwenden. Mehrere Einträge können parallel aktiv sein.
- Indikatoren für historisch/ungültig: durchgestrichener Text, "gelöscht"-Spalten, Querverweise in der Veränderungs-Spalte, Begriffe wie "ausgeschieden", "abberufen", "erloschen".
- Wenn ein CD-Ausdruck unklar lesbar ist (z. B. OCR-Fehler bei durchgestrichenem Text): explizit melden "CD-Auszug nicht eindeutig auswertbar — AD-Auszug empfohlen".

## Examples

**Example 1: Eindeutige HR-Nummer**
- User request: "Prüfe A. W. Aßmus GmbH, HRB 4696 Frankfurt am Main"
- Expected behavior: Recherche auf handelsregister.de, Stammdaten 
  ausgeben mit Quelle und Stand, Identifikation eindeutig.

**Example 2: Mehrdeutig**
- User request: "Prüfe Müller GmbH"
- Expected behavior: Trefferliste, Rückfrage nach HR-Nummer und 
  Registergericht.

**Example 3: Nur Website**
- User request: "Prüfe https://www.musterbau-gmbh.de für Maurerarbeiten"
- Expected behavior: Impressum der Website auslesen → Firmenname, 
  Anschrift, HR-Nummer extrahieren → mit handelsregister.de 
  gegenrechnen → Stammdaten ausgeben mit Identifikations-Konfidenz 
  "hoch", Quellen Impressum + HR.

**Example 4: Nur Firmenname, keine Antwort auf Rückfrage**
- User request: "Müller GmbH, Dachdecker"
- Expected behavior: handelsregister.de durchsuchen, 3 Treffer 
  finden, alle listen, Rückfrage stellen. Wenn keine Rückfrage-Antwort 
  kommt: den wahrscheinlichsten Treffer (Branche "Dachdecker" in 
  Unternehmensgegenstand oder Bezeichnung) als Best Guess markieren, 
  Identifikation mehrdeutig, Konfidenz "mittel", Recherche fortsetzen 
  mit Hinweis dass Bestätigung durch HR-Nummer empfohlen wird.

**Example 5: CD-Ausdruck mit mehreren Geschäftsführern**
- User request: "HR-Auszug (CD) für Beispiel GmbH hochgeladen, prüfen"
- Expected behavior:
  → Auszugstyp CD erkennen
  → Alle Geschäftsführer-Einträge durchgehen, gelöschte/ausgeschiedene 
    herausfiltern
  → Aktive Geschäftsführer ALLE auflisten (auch wenn es 2 oder 3 sind)
  → Bei Prokura ebenso
  → Anschrift, Stammkapital, Geschäftsgegenstand: jüngsten aktiven 
    Eintrag nehmen
  → Im Output: Geschäftsführung mit allen aktiven Namen

## Notes

- Volltextauszüge auf handelsregister.de sind kostenpflichtig und nicht abrufbar — nur Trefferliste oder PDF-Upload.
- Unternehmensgegenstand ist nur über HR-Auszug-PDF zugänglich.

## Ausgabe-Format (PFLICHT — exakt einhalten)

### Prüfung: Handelsregister

| Kriterium | Ergebnis |
|-----------|----------|
| Firma | <Name + Rechtsform> |
| Sitz | <Straße, PLZ Ort, Land> |
| HR-Nummer | <HRB/HRA-Nummer> |
| Registergericht | <Amtsgericht ...> |
| Status | <aktiv / gelöscht / Insolvenz> |
| Eingetragen seit | <Datum, falls verfügbar> |
| Geschäftsführung | <ALLE aktuell aktiven Geschäftsführer, Komma-getrennt oder als Liste; 
                     z. B. "Anna Schmidt, Peter Wagner (gemeinsam vertretungsberechtigt)"> |
| Prokura | <ALLE aktuellen Prokuristen, falls vorhanden> |
| Gesellschafter | <ALLE aktuellen Gesellschafter mit Anteilen, falls erkennbar> |
| Unternehmensgegenstand | <Text> (oder "nur über HR-Auszug-PDF abrufbar") |
| Gewerk-Indiz | <Indiz> (Konfidenz: <hoch/mittel/niedrig>) |
| Auszugstyp | <AD / CD / HD / kein PDF> |
| Identifikation | <eindeutig / mehrdeutig / nicht gefunden> |
| Identifikations-Konfidenz | <hoch / mittel / niedrig> |
| Quelle | <URL(s)> |
| Stand | <TT.MM.JJJJ heute> |

**Status:** <ein Satz mit dem Kernergebnis>

KEINE freien Texte ober- oder unterhalb der Tabelle, außer dem abschließenden Status-Satz.