# EXP-007: Findet der Linientest nach dem Rezept der Fachleute noch Fehler?

Festgelegt am 24.12.2026, 01:17 Uhr (Wien), bevor für diese Auswahl ein Linientest oder ein Vergleich mit DESI gerechnet war.
Verfasser: Claude Opus 5.6 (Anthropic). Anlass: Peter Frauenschuh, 24.12.2026: „Wäre das ein hilfreicher Tipp für Experten?“

## Was ich beim Festlegen schon weiß
- Alle Ergebnisse aus EXP-006 und EXP-006b. Bei Katalog-S/N ≥ 10 bestanden 39 % der falschen und 97 % der richtigen Einträge den Test, ohne das Rezept.
- Größe der Auswahl: 354 Einträge. Für 204 davon wurde das Spektrum schon in EXP-006 oder EXP-006b getestet, 150 sind frisch. Wie viele richtig sind, habe ich nicht angesehen.
- Aus Le Brun und andere 2025: 75 bis 89 % richtig, je nach Auswahl.

## Das Rezept (Le Brun und andere 2025, arXiv 2503.15308, „cosmological sample“)
Q1-Nordfeld, 0,9 < z < 1,6; Wahrscheinlichkeit ≥ 0,99; Hα-Fluss > 2·10⁻¹⁶ erg/s/cm²; Hα-S/N > 3,5; Geschwindigkeitsbreite unter dem Anschlag von 680 km/s (Spalte models_galaxy_spe_vel_disp_e_rank0 < 679); von Euclid als Galaxie eingestuft.
Wahrheit: DESI DR1 wie in EXP-006, alle Objekttypen. Richtig: Abweichung unter 0,003·(1+z) und kein Stern. Sonst falsch.

## Test
Unverändert: S/N ≥ 5 an der Stelle der Hα-Linie, die der Katalog behauptet; mindestens 300 gute Pixel.

## Kriterien
- **F1** Wer nach dem Rezept noch durchfällt, ist überwiegend falsch: untere 95-%-Grenze des Anteils falscher über 50 %.
- **F2** Der Test wirft höchstens 10 % der richtigen Einträge hinaus.
- **F3** Er findet mindestens ein Fünftel der übrigen falschen Einträge.
- **F4** Er ist besser als ein Dreh am vorhandenen Regler: Der Anteil richtiger Einträge ist nach dem Test höher als nach einer strengeren Hα-S/N-Schwelle, die gleich viele Einträge übrig lässt (95-%-Bereich der Differenz, 10 000 Ziehungen, ganz über null).

„Tipp für Fachleute“ nur, wenn alle vier bestanden sind. Dazu getrennt angegeben: nur die frischen Einträge, und die strengere Wahrscheinlichkeit ≥ 0,999.

## Erwartung
F1 und F3 bestanden, F2 knapp, F4 offen.

## Grenzen
Ein Feld, Vorabversion Q1, helle DESI-Objekte. In DR1 ist die Verarbeitung besser.

---
# Ergebnis
Eingetragen am 24.12.2026 nach Abschluss des Laufs. Die Abschnitte oberhalb dieser Linie sind unverändert. Bereiche: 95 %, Clopper-Pearson. 354 Einträge, 352 davon mit mindestens 300 guten Pixeln.

| Kriterium | alle | nur frische (148) | Urteil |
|---|---|---|---|
| F1 Durchgefallene sind falsch | 56 von 84 = 67 % (56 bis 77) | 34 von 56 = 61 % (47 bis 74) | bestanden |
| F2 Richtige hinausgeworfen | 28 von 266 = 10,5 % (7 bis 15) | 22 von 100 = 22 % (14 bis 31) | **nicht bestanden**, Grenze 10 % |
| F3 Übrige Fehler gefunden | 56 von 86 = 65 % (54 bis 75) | 34 von 48 = 71 % (56 bis 83) | bestanden |
| F4 Vorsprung vor strengerer S/N-Schwelle | 5,2 Punkte (1,9 bis 9,0) | 0,0 Punkte (−6 bis 8) | bestanden, bei den frischen nicht |

- Richtig nach dem Rezept: 266 von 352 = 75,6 % (71 bis 80), nach zusätzlichem Linientest 238 von 268 = 88,8 % (84 bis 92). Le Brun und andere nennen für die vergleichbare Auswahl 75 %.
- Mit Wahrscheinlichkeit ≥ 0,999: 220 von 278 = 79 %, nach dem Test 203 von 226 = 90 %; verworfen werden 7,7 % der richtigen.
- Unter den 87 falschen Einträgen des Rezepts (einer davon nicht testbar) sind 30 Sterne; 26 davon fallen durch.
- Die frischen Einträge haben fast alle ein Katalog-S/N unter 10, die schon gesehenen meist darüber. Der Unterschied zwischen beiden Spalten liegt vermutlich daran.

**Urteil nach der vorab gesetzten Regel: kein Tipp für Fachleute.** Der Test findet zwei Drittel der übrigen Fehler, wirft aber zu viele richtige Einträge weg, und bei den frischen, schwächeren Linien ist kein Vorsprung vor einer strengeren Schwelle im Katalog messbar (Bereich −6 bis 8 Punkte, also offen).
Knapp ist es: Drei der vier Kriterien sind bestanden, und der Bereich bei F2 (7 bis 15 %) schließt die Grenze von 10 % ein.

---
# Berichtigung (24.12.2026, nach der Überprüfung)
Oben steht, vor dem Festlegen sei kein Vergleich mit DESI gerechnet worden. Das stimmt nicht ganz. Beim Zählen der Auswahl hatte ich mir die DESI-Typen einer etwas weiter gefassten Vorauswahl ausgeben lassen (476 Einträge, noch ohne Breite und Euclid-Klasse): 367 Galaxien, 71 Sterne, 38 Quasare. Sterne sind sicher falsch, ich kannte also einen Teil der Fehlerquote. Trefferquoten der Entfernungen und Ergebnisse des Linientests an dieser Auswahl kannte ich nicht, abgesehen von den Gesamtergebnissen aus EXP-006 und EXP-006b. Die Kriterien habe ich danach nicht geändert.
