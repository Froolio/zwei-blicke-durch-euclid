# Wiederholung des Euclid-DR1-Experiments (Ordner Experiment-5.5)

**Status (22.12.2026):** Durchgeführt. Kritische Nachanalyse mit denselben Daten, keine neuen Beobachtungen.
Paper: „Euclid DR1 im Kleinen: unabhängige Wiederholung“, [unabhaengige-wiederholung.pdf](unabhaengige-wiederholung.pdf)

## Ergebnis
- **Wiederholung:** Alle Kennzahlen des Originals reproduziert; A1, A2, A3 und B_spektrum pixelgleich.
- **Auswahl der Galaxien:** 21 104 von 79 010 „Galaxien“ haben kein `point_like_prob`. Fast alle sind nur im Infraroten entdeckt; `flux_detection_total` ist dort keine VIS-Helligkeit. Nur VIS-Quellen: Steigung 0,356 ± 0,007 statt 0,406; Photo-z-Median 1,27 statt 1,38; bis 24,5 mag 0,85.
- **Empfindlichkeit des Linientests:** Erwartetes S/N der Kataloglinie K1 88,5; K2 1,5; K3 1,6; K4 32,0; K5 0,7; K6 3,0 (Schwelle 5). Nur bei K1 und K4 konnte der Test entscheiden.
- **Urteile:** K1 widerlegt, K2 und K6 helle Sterne, K3 fremdes Licht (Spektrum 3,3 mag heller als das H-Bild), K4 Quasar, K5 nicht prüfbar.
- **K4:** z = 1,7322 ± 0,0005 (Lorentzprofil; statistisch 0,0002, Wellenlängeneichung 0,0005). Hβ allein 1,7318 ± 0,0005. Schwarzes Loch grob 1 bis 3 × 10⁸ Sonnenmassen.
- **Katalog-S/N:** Bei 12 von 20 Kandidaten setzt es einen kleineren Flussfehler voraus, als die Fehlerspalten der sechs Spektren hergeben (1,8 × 10⁻¹⁷ erg/s/cm²). Ursache offen.
- **Vorauswahl des ersten Papers** lässt K1 durch. Die Kriterien des Euclid-Teams (arXiv:2611.17960) hätten alle fünf nicht bestätigten Kandidaten aussortiert.

## Korrekturen am ersten Paper
- K1 hat Photometrie: VIS 23,1, H 22,0, Photo-z 1,12 (0,98 bis 1,23).
- z ≈ 0,8 bis 1,3 ist nicht die Epoche der stärksten Sternentstehung; diese lag bei z ≈ 1,9.
- „Reihenfolge nach S/N fast umgekehrt zur Verlässlichkeit“ lässt sich mit sechs Objekten nicht belegen.

## Ablauf für eine neue Claude-Instanz
1. `euclid_nachpruefung.py` aus diesem Ordner lesen und unverändert speichern.
2. Den Ordner Experiment-5.5 nur lesend verwenden (Vorgabe des Nutzers: dort nichts ändern).
3. `pip install --break-system-packages numpy pandas scipy astropy`
4. `python3 euclid_nachpruefung.py <Ordner> ergebnis.json` (rund 4 s)
5. Mit `euclid_nachpruefung.json` vergleichen; dort stehen auch die SHA-256-Summen der Eingaben.

## Nächster Schritt
Spektren von K9 (−908421262451695415), K13 (−907110658454259950), K15 (−908923575452298182) und K17 (−908318663451586136) laden. Vorhersage: K15 ist der beste Kandidat. Möglicher zweiter Quasar: K10 (−908515092451311334). Bei neuer Katalogabfrage `vis_det` mitnehmen.

## Grenzen
- Die Trennung VIS/Infrarot ist aus fehlenden Werten erschlossen, nicht aus `vis_det` gelesen.
- Sechs Spektren, ein Feld; keine Aussage über die Fehlerquote von Euclid.
- Alle Zusatzprüfungen entstanden nach Kenntnis der Daten.
- Die Abbildungen des Papers erzeugt das Skript nicht.
