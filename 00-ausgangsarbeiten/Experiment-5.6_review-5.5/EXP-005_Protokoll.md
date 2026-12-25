# EXP-005: Nachprüfung von EXP-001 bis EXP-003 und helle Sterne

**Status (22.12.2026):** Durchgeführt. Explorativ: alle neuen Auswertungen entstanden nach Sicht der Daten von EXP-003.
Paper: „Drei Störquellen hinter ‚z > 3‘“, [drei-stoerquellen.pdf](drei-stoerquellen.pdf)

## Ergebnis
**Nachrechnung**
- Alle vier Eingabedateien haben die protokollierten SHA-256-Summen. Die vier Originalskripte liefen unverändert (Python 3.13.18, numpy 2.5.3, astropy 8.0.3, matplotlib 3.11.2). Alle sieben Ergebnisdateien sind byte-identisch mit dem Original.

**Methodische Prüfung von EXP-003**
- Zufallstreffer: 11,8 bei Verschiebung um 30″ wirken hoch, die Erklärung der Vorarbeit (Verdeckung um helle DESI-Objekte) hält. Median-Abstand 0,10″, nur 4 von 24 Treffern über 0,25″. 24 Treffer = 23 Euclid-Quellen (ein Stern doppelt).
- 121,6 nm ist genau genommen Lyman-α, nicht die Lyman-Kante (91,2 nm). Für Breitband bei z = 3 bis 5 trotzdem sinnvoll. Verhältnis (1+z_E)/(1+z_D) der 15 Fehlschätzungen: 1,89 bis 3,49, Median 2,66, keine Häufung bei 3,0, 3,29, 4,0 oder 4,4.
- DESI-Sternbefund in zwei Feldhälften wiederholt: Ring 3–4″ West 25,8-fach, Ost 26,2-fach.

**Neue Befunde (explorativ)**
- **Spitze bei phz_median = 3,60 bis 3,69:** 5.490 Quellen, erwartet ~2.050, Überschuss ~3.440 (7,6 %). 90-%-Bereich im Median 0,18 breit (Rest 0,56). 7 der 15 DESI-Fehlschätzungen liegen darin (erwartet 1,8; p = 0,001), wahre z 0,35 bis 1,20 → Attraktor der Schätzmethode, keine Kantenverwechslung. In EXP-001 keine Spitze, in EXP-002 (hell) kleine Erhöhung bei 3,6–3,8.
- **Helle Gaia-Sterne (G < 12):** Ring mit bis zu 6,5-facher Dichte; Reichweite wächst mit Helligkeit (G < 9 bis ~240″, G 11–12 bis ~60″). Zonen 300/180/90/45″ (vor Sicht der Profile festgelegt): 15.592 beobachtet, 7.330 erwartet, Überschuss 8.262 (18 %). Mit DESI-Sternen (10″): Überschuss 12.866 (28 %). 6 der 15 Fehlschätzungen in Zonen (erwartet 2,4).
- **Klumpen (Verkettung 10″, ≥ 5):** 695 Klumpen, 6.445 Quellen (14 %), größter 62. 74 % in Gaia-Zonen; 45 große Klumpen (≥ 20) zu 80 % näher als 180″ an Gaia-Stern (Zufall 43 %). Keine Galaxienhaufen (87/321 gegen 82/323). 68 % bei z = 4,0 bis 4,75. Die sechs größten zeigen im Legacy-Survey-Bild DR9 einen übersättigten Stern daneben.
- **Bilanz:** Überschuss ~15.900 Quellen (35 %) = Sternzonen 12.866 + Klumpen außerhalb 1.588 + Spitze außerhalb 1.438.
- Verdächtige Quellen haben engere Fehlerbereiche: mehrdeutig 24 % gegenüber 40 % bei unauffälligen.

## Daten
- Datei A und B aus EXP-003 (SHA-256 `66a4aa64…`, `e84f7b59…`).
- **Gaia DR3 über IRSA**, 2.700 Zeilen, 110.208 Bytes, SHA-256 `b57d2f878b596866872eb930aee8195879d07fb94e3ee1702c3b30069d0a22a3`:
```sql
SELECT ra, dec, phot_g_mean_mag FROM gaia_dr3_source
WHERE CONTAINS(POINT('ICRS',ra,dec), CIRCLE('ICRS',269.5,66.0,4.0))=1 AND phot_g_mean_mag < 12
```
```
https://irsa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+ra,dec,phot_g_mean_mag+FROM+gaia_dr3_source+WHERE+CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',269.5,66.0,4.0))=1+AND+phot_g_mean_mag%3C12
```
Ohne `CONTAINS` (nur RA/Dek-Bereich) lief die Abfrage über eine Minute ohne Ergebnis. Die Datei wurde am 22.12.2026 im eingebauten Browser abgerufen und landete als `sync.csv` im Download-Ordner des Nutzers.

## Ablauf für eine neue Claude-Instanz
1. Dieses Protokoll, `exp005_nachpruefung.py` und `exp003_spektren.py` lesen und unverändert speichern.
2. Dateien A, B (EXP-003) und die Gaia-Liste vom Nutzer anhängen lassen.
3. `pip install --break-system-packages numpy scipy`
4. `python3 exp005_nachpruefung.py EUCLID.csv DESI.csv GAIA.csv ergebnis` (Laufzeit ~7 s)
5. Mit `exp005_ergebnis.json` vergleichen.

## Festgelegte Parameter
| Parameter | Wert |
|---|---|
| Spitze / Vergleichsbereiche | 3,60–3,69 / 3,40–3,59 und 3,70–3,89 |
| Klumpen | Verkettung 10″, mindestens 5 Quellen |
| Gaia-Zonen | G < 9: 300″, 9–10: 180″, 10–11: 90″, 11–12: 45″ |
| Vergleich Gaia | Sternpositionen um 600″ in vier Richtungen verschoben |
| Auswertekreis Gaia | 3,8° um RA 269,5° / Dek 66,0° |

## Grenzen
- Explorativ; Bilanz hängt von Radien, Verkettung und Vergleichsbereichen ab.
- Nur Überschuss gezählt, keine Einzelzuordnung.
- Bildprüfung nur an sechs Klumpen im Legacy Survey, nicht in Euclid-Bildern.
- `spurious_flag` weiter ungeprüft (IRSA aus der Rechenumgebung gesperrt).

## Nächster Schritt
EXP-004 (`spurious_flag`) mit Vorhersage: Wirkt das Feld, sinkt der Anteil in Gaia-Zonen von 34 % auf ~16 % und die Klumpen verschwinden; die Spitze bei 3,64 bleibt.

## Quellenangabe
Euclid Q1 (DOI 10.57780/esa-2853f3b), DESI DR1, Gaia DR3 (ESA/Gaia DPAC), Legacy Surveys DR9.

## Laufprotokoll
| Datum | Daten | Ergebnis | Bemerkung |
|---|---|---|---|
| 22.12.2026 | EXP-001–003 original | 7/7 Dateien identisch | Nachrechnung |
| 22.12.2026 | A, B, Gaia G < 12 | siehe oben | Skript 1.0 |
