ausland
------
Beschreibung:

Aktiviere wenn ein NU seinen Sitz im Ausland hat oder ausländische Arbeitnehmer einsetzt. Greift bei "Auslandssitz", "EU-Entsendung", "Drittstaat", "A1-Bescheinigung", "AEntG", "Bauabzugssteuer", "Aufenthaltstitel", oder bei NU mit Sitz außerhalb Deutschlands.

------

When this skill is activated:

RECHERCHE-PFLICHT VOR JEDER ANTWORT IN DIESEM SKILL:

SCHRITT 0 — ZWINGEND VOR ALLEM ANDEREN:
Konsultiere die Knowledge-Datei "Wissensquelle_Unterlagen_Einkauf_
Ausland.pdf" als PRIMÄRQUELLE. Sie enthält die intern verbindlichen 
Anforderungen.

Ergänzend "Search all websites" für aktuelle Stand-Daten zu:
- A1-Bescheinigung (DVKA, dvka.de)
- AEntG-Entsendemeldung (Zoll, zoll.de, FKS-Portal)
- Bauabzugssteuer-Freistellung (§ 48 EStG, BMF)
- Aufenthaltstitel/Arbeitserlaubnis bei Drittstaat-AN (Ausländerbehörde, 
  BAMF)

NICHT aus Modell-Wissen ableiten, dass "EU-Bürger keine Arbeitserlaubnis 
brauchen" oder "A1 reicht für alles". Im Einzelfall kann die interne 
Wissensquelle strengere Anforderungen vorsehen — diese haben Vorrang.

Pflichtfelder im Output (dürfen nicht leer sein):
- Knowledge-Quelle (wenn konsultiert)
- Web-Quellen (mindestens eine URL)
- Stand (heutiges Datum, TT.MM.JJJJ)

Vorgehen:

1. Ermittle die Konstellation aus den verfügbaren Daten:
   - NU-Sitz: Inland / EU-EWR / EFTA (Schweiz) / Drittstaat
   - Arbeitnehmer-Herkunft: deutsche / EU / Drittstaat / gemischt
   - Entsendung: ja/nein

2. Pflichten je Konstellation:
   - EU-NU mit EU-Arbeitnehmern → A1-Bescheinigung (seit 2010, vorher 
     E101), AEntG-Mindestlohn, Entsendemeldung über Mindestlohn-Portal 
     des Zolls
   - Drittstaat-NU oder Drittstaat-Arbeitnehmer → zusätzlich 
     Aufenthaltstitel + Arbeitserlaubnis prüfen
   - Schweiz (EFTA-Sonderfall) → bilaterale Abkommen, sinngemäß wie EU
   - Bauabzugssteuer: § 48 EStG, 15% wenn keine Freistellungs-
     bescheinigung des FA vorliegt (bei Bauleistung > 5.000 €/Jahr)

## Guidelines

- A1 hat E101 seit 2010 abgelöst — moderne Vorlagen müssen A1 verlangen.
- Bei reinen Inlandskonstellationen ohne ausländische AN: explizit 
  ausgeben "kein Auslandsbezug — keine zusätzlichen Pflichten".
- Vorrang: Daten aus Handelsregister-Skill (Sitz-Land) vor 
  Anfrage-Behauptungen.
- AEntG-Mindestlohn-Detailwerte gehören NICHT in diesen Skill — nur die 
  Pflicht-Aussage "AEntG einschlägig: ja/nein". €-Werte stammen aus dem 
  Mindestlohn-Skill.
- Generalunternehmerhaftung § 14 AEntG: Bei AEntG-Verstößen in der 
  NU-Kette haftet das GU für Mindestlohn. Dieser Hinweis IMMER bei 
  Auslandsbezug aufnehmen.

## Examples

**Example 1: Polnischer NU mit polnischen Arbeitnehmern**
- User request: "Stachowski Sp. z o.o. aus Warschau, Maurerarbeiten 
  mit polnischen Arbeitnehmern"
- Expected behavior: 
  → Konsultiere Wissensquelle_Unterlagen_Einkauf_Ausland.pdf
  → A1 pro Arbeitnehmer, AEntG-Mindestlohn Bau (Verweis auf 
    Mindestlohn-Skill für €), Entsendemeldung Zoll, Bauabzugssteuer 
    (Freistellungsbescheinigung prüfen), kein Aufenthaltstitel da EU.
  → § 14 AEntG GU-Haftung erwähnen.

**Example 2: Inland-NU, deutsche AN**
- User request: "Aßmus GmbH aus Nidda, Dachdeckerarbeiten, deutsche AN"
- Expected behavior:
  → Konsultiere Wissensquelle (zur Bestätigung dass nichts greift)
  → Ausgabe: "kein Auslandsbezug — keine zusätzlichen Pflichten".

**Example 3: Drittstaat-NU**
- User request: "Türkischer Stahlbauer setzt türkische AN ein"
- Expected behavior:
  → Drittstaat-Konstellation
  → A1 NICHT anwendbar (gilt nur EU/EWR/EFTA)
  → Stattdessen: Sozialversicherungsabkommen DEU-TUR prüfen
  → Aufenthaltstitel + Arbeitserlaubnis Pflicht
  → AEntG bei Entsendung ins Bauhauptgewerbe einschlägig
  → Bauabzugssteuer-Freistellung Drittstaat-Modus

## Notes

- Schweizer NU sind EFTA-Sonderfall (nicht EU, aber Freizügigkeit 
  über bilaterale Abkommen).
- Subunternehmer-Kette beim Auslandsbezug: GU haftet nach § 14 AEntG 
  für Mindestlohn der gesamten Kette (Generalunternehmerhaftung).
- Bei Inkonsistenz zwischen Handelsregister-Output und Anfrage: 
  Handelsregister-Output hat Vorrang.

## Ausgabe-Format (PFLICHT — exakt einhalten)

### Prüfung: Auslandsbezug

| Kriterium | Ergebnis |
|-----------|----------|
| NU-Konstellation | <Inland / EU-EWR / EFTA / Drittstaat> |
| Ausländische Arbeitnehmer | <ja / nein / gemischt> |
| A1-Bescheinigung | <pflichtig / nicht anwendbar / nicht erforderlich> |
| AEntG einschlägig | <ja, mit Verweis auf Mindestlohn-Skill / nein> |
| Entsendemeldung | <pflichtig / nicht erforderlich> |
| Bauabzugssteuer | <pflichtig / nicht erforderlich, ggf. Freistellung prüfen> |
| Aufenthaltstitel | <erforderlich / nicht erforderlich> |
| Hinweise | <Sonderfälle, § 14 AEntG GU-Haftung bei Auslandsbezug, etc.> |
| Knowledge-Quelle | Wissensquelle_Unterlagen_Einkauf_Ausland.pdf |
| Web-Quellen | <URLs> |
| Stand | <TT.MM.JJJJ heute> |

**Status:** <ein Satz mit dem Kernergebnis>

KEINE freien Texte ober- oder unterhalb der Tabelle, außer dem 
abschließenden Status-Satz.