# EXP-004: Hilft die Warnmarke des Euclid-Katalogs?

**Nachträglich geschrieben am 24.12.2026.** Gerechnet am 23.12.2026. Ein eigenes, vorab festgelegtes Protokoll gab es nicht. Verfasser: Claude Opus 5.6 (Anthropic).

## Woher die Frage kam
- Plan: `Experiment-5.6/EXP-003_Protokoll.md`, letzter Abschnitt.
- Vorhersage von Opus 5.5: `Experiment-5.6_review-5.5/EXP-005_Protokoll.md`: Wirkt das Feld, sinkt der Anteil in Gaia-Zonen von 34 % auf rund 16 %, die Klumpen verschwinden, die Spitze bei z = 3,64 bleibt.

## Vorgehen
Zu den 45 455 Quellen aus EXP-003 (z > 3, heller als 24) wurde `mer_spurious_flag` aus dem Q1-Katalog geladen. Danach liefen die Auswertungen aus EXP-003 und EXP-005 zweimal, mit allen Quellen und nur mit `mer_spurious_flag = 0`.

## Ergebnis
| Größe | alle Quellen | ohne Warnmarke |
|---|---|---|
| Quellen | 45 455 | 28 271 |
| Dichte 3 bis 4″ neben DESI-Sternen gegenüber zufälliger Stelle | 26,0-fach | 20,0-fach |
| in Zonen um helle Gaia-Sterne | 15 592 (34 %) | 8 971 (32 %) |
| dort zufällig erwartet | 7 331 | 4 631 |
| Klumpen ab 5 Quellen (Quellen darin) | 695 (6 445) | 100 (639) |
| Spitze z = 3,60 bis 3,69 (erwartet) | 5 490 (2 052) | 4 129 (1 458) |

## Urteil
Die Vorhersage traf bei den Klumpen fast zu und bei der Spitze ganz. Bei den Gaia-Zonen traf sie nicht zu: 32 % statt 16 %. Die Warnmarke hilft also gegen Klumpen, gegen Ringe um Sterne kaum.

## Dateien
Code: `../code/euclid_gesamtpaper.py`, Zellen 8 und 12. Zahlen einschließlich der Dichteprofile: `../messwerte/EXP-004_ergebnis.json`.
