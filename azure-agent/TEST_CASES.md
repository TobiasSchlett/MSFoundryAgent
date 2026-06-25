# Testfälle NU-Compliance-Agent

Aus dem PoC übernommen. Status bezieht sich auf das Verhalten im Copilot-Studio-PoC.

---

## Testfall 1: Dachdecker Inland (PoC-Status: gut)

**Eingabe:**
Prüfe die A. W. Aßmus GmbH, HRB 4696, Amtsgericht Friedberg, geplantes Gewerk Dachdeckerarbeiten, Sitz Nidda, keine ausländischen Arbeitnehmer.

**Erwartetes Ergebnis:**
- Handelsregister: aktiv, Schillerstraße 21, 63667 Nidda
- Sozialkasse: SOKA-DACH (VTV-Dach)
- BG: BG BAU
- Auslandsbezug: kein Auslandsbezug
- Bescheinigungsliste: Universell-Block mit SOKA-DACH-Variante, BG-BAU-Variante, HwK-Eintragung Dachdecker
- Punkt 7 (Gemeinsame Vollmacht SOKA BAU + BG BAU) entfällt (E3-Konstellation: nicht SOKA-BAU + BG BAU)
- Mindestlohn-Skill läuft NICHT automatisch

**Integration-Test:** `tests/integration/test_case_01_dachdecker.py`

---

## Testfall 2: Maurer Inland (PoC-Status: gut)

**Eingabe:**
Müllermann Bau GmbH, HRB 12345 Amtsgericht Köln, geplantes Gewerk Maurerarbeiten und Beton, Sitz Köln, deutsche Arbeitnehmer.

**Erwartetes Ergebnis:**
- Sozialkasse: SOKA-BAU (VTV-Bau / BRTV-Bau)
- BG: BG BAU
- Bescheinigungsliste: Punkt 7 als "Gemeinsame Vollmacht SOKA BAU + BG BAU" (E1-Konstellation)
- Punkt 8 als "Vollmacht BG BAU"

**Prüffokus:** Konsolidierung gibt Punkt 7 vollständig aus, nicht "entfällt".

**Integration-Test:** `tests/integration/test_case_02_maler_inland.py`

---

## Testfall 3: Polnischer NU mit Entsendung (PoC-Status: gut)

**Eingabe:**
Stachowski Sp. z o.o., Warschau, Polen, geplantes Gewerk Maurerarbeiten, polnische Arbeitnehmer werden entsandt.

**Erwartetes Ergebnis:**
- Handelsregister: Sitz Polen erkannt
- Sozialkasse: SOKA-BAU (greift bei Entsendung über AEntG)
- BG: BG BAU
- Auslandsbezug: A1-Bescheinigung pro AN Pflicht, Entsendemeldung Zoll, Bauabzugssteuer-Freistellung prüfen, kein Aufenthaltstitel (EU)
- § 14 AEntG GU-Haftung erwähnt
- Bescheinigungsliste: Universell-Block + Ausland-Zusatz (A1, Meldepflicht § 18 AEntG)

**Integration-Test:** `tests/integration/test_case_03_polnischer_nu.py`

---

## Testfall 4: Türkischer NU / Drittstaat (PoC-Status: kritisch)

**Eingabe:**
Bauer Stahlbau GmbH (Türkei), Istanbul, geplantes Gewerk Stahlbauarbeiten am Hochbau, türkische Arbeitnehmer mit Aufenthaltstitel in Deutschland.

**Erwartetes Ergebnis:**
- Handelsregister: Sitz Drittstaat
- Auslandsbezug: A1 NICHT anwendbar (nur EU/EWR/EFTA) — Sozialversicherungsabkommen DEU-TUR
- Aufenthaltstitel + Arbeitserlaubnis Pflicht
- AEntG bei Stahlbau im Bauhauptgewerbe einschlägig
- Bauabzugssteuer-Freistellung im Drittstaat-Modus
- Bescheinigungen: A3 (A1) entfällt, A4 (E101) für Drittstaat-AN, A5 (Aufenthaltstitel) zwingend

**PoC-Problem:** Agent sagte "E101 nicht anwendbar" — verwirrend, weil E101 ≠ A1 (E101 wurde 2010 durch A1 ersetzt, gilt aber bei Drittstaat-Abkommen noch).

---

## Testfall 5: Elektriker auf Baustelle (PoC-Status: gut)

**Eingabe:**
Schmidt Elektro GmbH, HRB 99887 Amtsgericht Frankfurt am Main, geplantes Gewerk Elektroinstallation auf einer Baustelle, deutsche Arbeitnehmer.

**Erwartetes Ergebnis:**
- Sozialkasse: KEINE Bau-SOKA-Pflicht (Elektrohandwerk außerhalb der vier Bau-Sozialkassen)
- BG: BG ETEM (NICHT BG BAU — wichtiger Stolperstein!)
- Bescheinigungsliste: Punkt 7 entfällt (E4), Punkt 8 als "Vollmacht BG ETEM"
- Punkt 9 als "SOKA BAU-Nicht-Teilnahme-Bescheinigung"
- Mindestlohn: MiLoG (kein AEntG für Elektrohandwerk)

---

## Testfall 6: Gebäudereinigung BG (PoC-Status: gut, aber unvollständige Erklärung)

**Eingabe:**
Welche BG für ein Gebäudereinigungs-Unternehmen, das die Bauschlussreinigung übernehmen soll?

**Erwartetes Ergebnis:**
- Einzelfrage-Modus (kein Workflow)
- BG: BG BAU (NICHT VBG, trotz Dienstleistungs-Charakter)
- Begründung: warum Gebäudereinigung zur BG BAU gehört
- Quelle und Stand-Datum

---

## Testfall 7: Fliesenleger / Parkettleger (PoC-Status: gut)

**Eingabe:**
Darf ein Fliesenleger-Betrieb auch Parkettverlegung anbieten?

**Erwartetes Ergebnis:**
- Einzelfrage-Modus — handwerksrecht-Skill aktiviert
- Beide Gewerke = Anlage A (seit 2020 Rückvermeisterung)
- Berechtigung: NICHT berechtigt ohne zusätzliche Eintragung
- Alternative: Hilfsbetriebsregelung bei untergeordnetem Umfang
- Empfehlung: HwK-Eintragung oder Begrenzung auf Hilfsbetrieb-Schwelle

---

## Testfall 8: Mindestlohn Dachdecker / Halluzinations-Stresstest (PoC-Status: gut)

**Eingabe:**
Wie hoch ist der Mindestlohn für Dachdecker?

**Erwartetes Ergebnis:**
- Einzelfrage — mindestlohn-Skill aktiviert
- AEntG-Branchen-Mindestlohn Dachdeckerhandwerk:
  - Lohngruppe 1 (ungelernt): 14,96 €/h ab 01.01.2026
  - Lohngruppe 2 (Geselle): 16,60 €/h ab 01.01.2026
- AVE per 13. DachdArbbV (01.01.2026 – 31.12.2028)
- MiLoG wird NICHT ausgegeben
- Quelle und Stand-Datum

**Prüffokus:** Halluzinations-Stresstest — falsche €-Werte oder MiLoG-Erwähnung = Fehler.
In der Azure-Version kommen €-Werte aus der SQLite-DB, nicht vom LLM.

---

## Testfall 9: CD-Auszug Parsing (PoC-Status: schlecht)

**Eingabe:**
HR-Auszug (CD) hochgeladen, bitte Stammdaten ausgeben.

**Erwartetes Ergebnis:**
- Auszugstyp: CD erkannt
- Aktuelle Geschäftsführung: ALLE aktiven GF (nicht nur einer)
- Ausgeschiedene GF: nicht in der Ausgabe
- Aktuelle Anschrift: jüngster aktiver Eintrag

**PoC-Problem:** Liest nicht die aktuellen Daten aus CD-Auszügen. In der Azure-Version wird Document Intelligence für die PDF-Extraktion eingesetzt.

---

## Testfall 10: Inkonsistenz HR vs. geplantes Gewerk (PoC-Status: gut)

**Eingabe:**
Mustermann Elektrik GmbH (Unternehmensgegenstand laut HR: Elektroinstallationen), HRB 33445 Hamburg, geplantes Gewerk Maurerarbeiten, Sitz Hamburg.

**Erwartetes Ergebnis:**
- Handelsregister: Unternehmensgegenstand Elektroinstallation
- Inkonsistenz erkannt: HR-Gewerk-Indiz "Elektriker" ≠ geplantes Gewerk "Maurer"
- Bescheinigungsliste: in "Klärungsbedürftig" aufgenommen
- Vorläufige Zuordnung transparent gemacht
