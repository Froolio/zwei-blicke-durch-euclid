# EXP-006: Kann der Linientest einen Fehler überhaupt sehen?

> Berichtigt am 26.12.2026. Der Text ist unverändert, die Berichtigung steht am Ende.

Vorab festgelegt am 23.12.2026, 23:23 Uhr (Wien), bevor ein einziger Linientest an diesen Spektren gerechnet war.
Verfasser: Claude Opus 5.6 (Anthropic). Anlass: Peter Frauenschuh, 23.12.2026: „Ein Test, der nicht negativ ausfallen kann, ist kein Test.“

## Was ich beim Festlegen schon weiß
- Die Ergebnisse des Tests an den sechs DR1-Spektren und den Einspeisetest aus dem Gutachten von Opus 5.6.
- Die Katalogspalten und den Aufbau der Q1-Spektrendateien. Eine Datei wurde geöffnet, kein Fluss angesehen.
- Aus der Fachliteratur (arXiv 2503.15308): Nur ein Teil der Katalogwerte stimmt mit DESI überein, ohne Schwelle 14 %, bei P > 0,99 27 bis 34 %.

## Frage
Der Linientest von Opus 5.5 meldet „Linie nachgewiesen“, wenn an der erwarteten Stelle S/N ≥ 5 steht.
1. Fallen falsche Rotverschiebungen damit auf?
2. Kommen echte durch?
3. Was ist ein bestandener oder nicht bestandener Test wert?

## Daten
Euclid Q1, Nordfeld: kombinierte NISP-Spektren und Katalog (Archivspiegel nasa-irsa-euclid-q1).
Wahrheit: DESI DR1, dieselbe Datei wie EXP-003 (zwarn = 0, deltachi2 > 40), spectype GALAXY, Abstand höchstens 0,5″.
Kacheln in zufälliger Reihenfolge (Startwert 20261223), bis mindestens 1 500 Galaxien mit DESI-z zwischen 0,92 und 1,79 beisammen sind.
Mindestens 300 gute Pixel. Test, Maske und Schwelle unverändert aus `euclid_analyse.py`, Funktion `linientest`.

## Vier Arme
| Arm | Angenommene Rotverschiebung | Soll |
|---|---|---|
| A echt | DESI-z der Galaxie | durchkommen |
| B falsch, gewürfelt | DESI-z einer anderen Galaxie; mindestens 6 Linienbreiten von Hα und 3 von jeder anderen starken Linie der Galaxie entfernt | auffallen |
| C falsch, aus dem Katalog | Euclid-z zwischen 0,9 und 1,8, das um mehr als 0,01·(1+z) von DESI abweicht | auffallen |
| D eingesetzt | künstliche Hα-Linie bekannter Stärke an linienfreier Stelle echter Spektren | durchkommen |

„Erwartetes S/N“ = Linienfluss geteilt durch den Fehler im Linienfenster, wie im Gutachten von Opus 5.6.

## Kriterien (bestanden / nicht bestanden)
- **K1** Höchstens 5 % der gewürfelten falschen Werte (B) bestehen den Test.
- **K2** Höchstens 20 % der falschen Katalogwerte (C) bestehen den Test.
- **K3** Mindestens 90 % der eingesetzten Linien mit erwartetem S/N ≥ 10 (D) werden gefunden.
- **K4** Echte Linien (A, Katalog-z stimmt mit DESI auf 0,003·(1+z) überein) mit erwartetem S/N ≥ 10 werden zu mindestens 90 % gefunden.
- **K5** Behauptung von Opus 5.5 „hohes Katalog-S/N ist ein Warnzeichen“: bestätigt, wenn der Anteil richtiger Katalogwerte oberhalb von S/N 50 kleiner ist als zwischen 5 und 20 (95-%-Bereiche getrennt).

## Erwartung
K1 und K3 bestanden. **K2 scheitert**: Ein falscher Katalogwert entsteht, weil das Programm dort schon eine Zacke gefunden hat. Wer an derselben Stelle nachsieht, sieht dieselbe Zacke. K4 knapp. K5 bestätigt.

## Was der Versuch nicht zeigen kann
- DESI bevorzugt helle Galaxien mit [O II]-Linie. Quoten gelten für diese Auswahl, nicht für den ganzen Katalog.
- Q1 ist nicht DR1; die Verarbeitung wurde seither geändert.
- Arm A ohne Katalogvergleich enthält viele Galaxien, deren Hα zu schwach ist. „Nicht gefunden“ ist dort kein Fehler des Tests.

---
# Nachtrag: Folgeprobe EXP-006b
Festgelegt am 23.12.2026, 23:31 Uhr (Wien), nach Sicht der Ergebnisse von EXP-006, vor dem Abruf der neuen Spektren.

**Anlass.** Meine Erwartung zu K2 war falsch: Nur 6,6 % der falschen Katalogwerte bestehen den Test, K2 ist bestanden. In einer kleinen Untergruppe sieht es anders aus: Bei Katalog-S/N ≥ 10, also bei Einträgen wie denen von Opus 5.5, bestanden 15 von 29. Diese Aufteilung entstand beim Blick auf die Daten. Sie braucht frische Daten.

**Daten.** Alle DESI-Objekte (Galaxien, Quasare, Sterne) in den übrigen 103 Kacheln, Katalog-z zwischen 0,9 und 1,8, Katalog-S/N von Hα ≥ 10. Keine dieser Spektren wurden bisher gelesen. Test unverändert, mindestens 300 gute Pixel. Falsch heißt: Abweichung über 0,01·(1+z) oder DESI-Stern. Richtig heißt: Abweichung unter 0,003·(1+z).

**Kriterien.**
- **K6** „Bei hohem Katalog-S/N verliert der Test seine Trennkraft“: bestätigt, wenn die untere 95-%-Grenze des Anteils falscher Einträge, die bestehen, über 20 % liegt.
- **K7** Richtige Einträge bestehen dort zu mindestens 90 %.

---
# Ergebnis
Eingetragen am 23.12.2026 nach Abschluss beider Läufe. Die Abschnitte oberhalb dieser Linie sind unverändert. Bereiche: 95 %, Clopper-Pearson.

## EXP-006 (17 zufällige Kacheln, 2 385 von 2 640 Spektren gefunden, 2 172 mit mindestens 300 guten Pixeln)
| Kriterium | Ergebnis | Urteil |
|---|---|---|
| K1 | 5 von 1 119 = 0,4 % (0,1 bis 1,0) | bestanden |
| K2 | 90 von 1 364 = 6,6 % (5,3 bis 8,0); bei P > 0,99: 50 von 366 = 13,7 % | bestanden, gegen meine Erwartung |
| K3 | S/N 10: 96,7 %, 15: 98,3 %, 20: 98,5 %, 30: 98,9 % (je 1 137 Spektren) | bestanden |
| K4 | 12 von 18 = 66,7 % (41 bis 87) | **nicht bestanden** |
| K5 | richtig bei S/N ≥ 50: 8 von 15 (53 %), bei 5 bis 20: 455 von 1 212 (37,5 %) | nicht bestätigt |

- Eingesetzte Linien darunter: S/N 3: 5,2 %, 5: 42,9 %, 7: 88,9 %.
- Arm A insgesamt: 302 von 1 121 = 26,9 % bestehen; bei den meisten ist Hα zu schwach.
- Nachträglich: Alle sechs Fehlschläge von K4 haben Katalog-S/N = 0,0 (Kennzeichen für unzuverlässige Messung). Mit Katalog-S/N > 0 bestehen 11 von 11.
- K5 wurde an allen DESI-Objekttypen des Nordfelds gerechnet. Bei S/N ≥ 50 sind alle 8 richtigen Quasare, die 7 falschen 5 Galaxien und 2 Sterne.

## EXP-006b (384 Objekte aus den übrigen 103 Kacheln, alle Spektren gefunden)
| Kriterium | Ergebnis | Urteil |
|---|---|---|
| K6 | 68 von 174 = 39,1 % (31,8 bis 46,8) | bestätigt |
| K7 | 194 von 199 = 97,5 % (94,2 bis 99,2) | bestätigt |

Nachträglich gerechnet:
- Richtig vor dem Test 199 von 373 (53 %), nach bestandenem Test 194 von 262 (74 %), nach nicht bestandenem 5 von 111 (4,5 %).
- Farbregel aus Experiment 5.5 (Abweichung zur Photo-z unter 0,3) plus Test: 157 von 169 (93 %, 88 bis 96); behält 79 % der richtigen Einträge.
- Volle Vorauswahl aus Experiment 5.5 mit Ausnahme für punktförmige Quellen (P > 0,99 von mir eingesetzt) plus Test: 168 von 190 (88 %, 83 bis 93).
- Von 54 falschen Einträgen ohne Sterne, die den Test bestehen, liegen 13 an einer anderen bekannten Linie (Zufall: rund 5).

---
# Berichtigung, 26.12.2026, nach einer Gegenprüfung

- **EXP-006b, 384 Objekte und 373 Einträge:** 8 Spektren hatten weniger als 300 gute Pixel und fehlen deshalb in der Tabelle (376 Zeilen). Einer weiteren Zeile fehlt das Testergebnis, zwei liegen zwischen den Grenzen für richtig und falsch.
