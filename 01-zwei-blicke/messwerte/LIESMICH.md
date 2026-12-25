# Messwerte zu „Zwei Blicke durch Euclid“

Geschrieben am 24.12.2026 aus den gespeicherten Zwischenergebnissen der Rechenskripte. Linien heißt überall Hα. „Linientest bestanden“ heißt Signal/Rauschen ab 5.

**EXP-004_ergebnis.json:** Quellenzahlen, Dichteprofile um DESI-Sterne und -Galaxien (`R` sind die Ringgrenzen in Bogensekunden), Bilanzen mit allen Quellen (`alle`) und ohne Warnmarke (`flag0`), dazu Histogramme des Feldes aus Experiment 5.5.

**EXP-006_spektren.csv**, ein Spektrum je Zeile
- `id` Euclid-Objekt, `z` Entfernung laut DESI, `zs` laut Euclid-Spektrum, `P` Wahrscheinlichkeit laut Katalog
- `A` Linie bei der wahren Entfernung prüfbar, `C` Katalogwert falsch und prüfbar
- `sA`, `sB`, `sC` Ergebnis des Linientests bei der wahren, einer gewürfelten und der falschen Entfernung aus dem Katalog; `eA`, `eB`, `eC` die Messfehler dazu (10⁻¹⁶ erg/s/cm²); `zB` der gewürfelte Wert
- `nahC`, `nahHa` ob an der falschen Stelle zufällig eine echte Linie liegt
- `F` Linienstärke laut Katalog (10⁻¹⁶ erg/s/cm²), `sncat` ihr Signal/Rauschen, `phz` Entfernung aus der Farbe, `ng` brauchbare Bildpunkte, `ps` Wahrscheinlichkeit für Punktform

**EXP-006_eingesetzte_linien.csv:** `w` Stärke der eingesetzten Linie als Vielfaches des Rauschens, `s0` Test vorher, `s1` nachher.

**EXP-006b_spektren.csv:** wie oben, dazu `typ` laut DESI, `s` und `e` Test und Fehler beim Katalogwert, `det` und `h` Helligkeit im Suchbild und im H-Band (µJy), `falsch` und `richtig` das Urteil nach DESI. Fälle dazwischen tragen keines von beiden.

**EXP-007_spektren.csv:** Spaltennamen ausgeschrieben. `frisch` heißt, das Spektrum war vorher noch nie im Test. Vor der Auswertung fielen Einträge mit weniger als 300 brauchbaren Bildpunkten weg.

**EXP-004_warnmarken.csv:** die nachgeladenen Warnmarken (`mer_spurious_flag`) je Quelle, Grundlage von EXP-004.

**K4_gaia_dr4.csv:** Eintrag des Quasars K4 im Gaia-Katalog DR4, abgefragt von Peter Frauenschuh. Spaltennamen wie im Gaia-Archiv.
