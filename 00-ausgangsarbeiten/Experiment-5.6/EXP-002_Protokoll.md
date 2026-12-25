# EXP-002: Hängt der Ausläufer bei z > 3 von der Helligkeit ab?

**Status (22.12.2026):** Mit echten Daten durchgeführt, mit einer dokumentierten Abweichung vom Plan (siehe unten).

## Ergebnis
| Gruppe | Galaxien | Median z | Anteil z > 3 | davon mehrdeutig (Intervall unter z = 2) | umgekehrt: z ≤ 3, aber Intervall über z = 3 |
|---|---|---|---|---|---|
| Hell (I_E < 24,5) | 4.529 | 0,83 | 5,3 ± 0,3 % | 55 ± 3 % | 13 % |
| Schwach | 15.471 | 1,85 | 17,5 ± 0,3 % | 93 ± 1 % | 71 % |
| Hell, nur Flag 0 | 3.946 | 0,81 | 5,2 ± 0,4 % | 52 ± 3 % | 11 % |
| Schwach, nur Flag 0 | 4.925 | 1,32 | 16,4 ± 0,5 % | 83 ± 1 % | 44 % |

- Der Ausläufer bei z > 3 hängt stark von der Helligkeit ab.
- Bei schwachen Galaxien ist die Rotverschiebung meist nicht festgelegt. **Die Unsicherheit geht in beide Richtungen:** Auch 71 % der schwachen Galaxien mit z ≤ 3 könnten laut Intervall jenseits von z = 3 liegen. Aus den Intervallen allein folgt daher nicht, dass es zu viele ferne Galaxien gibt. Die Richtung des Fehlers (zu viele bei z = 3 bis 5) belegt nur der Fachartikel, und zwar für I_E < 24,5.
- „Mehrdeutig“ heißt nicht „falsch“: Der Median liegt über 3, also spricht mindestens die Hälfte der Wahrscheinlichkeit für z ≥ 3.
- Helle Gruppe: Gipfel bei z = 0,4 bis 0,6, breit bis 1,0. Das passt ungefähr zur Erwartung (0,5 bis 0,8).
- **Nachtrag aus EXP-003:** Die folgende Erklärung wurde dort mit 15 Fällen nicht bestätigt. Außerdem häufen sich z > 3-Quellen stark um Sterne; ein Teil des Ausläufers besteht also wahrscheinlich aus Artefakten, die hier nicht herausgefiltert wurden.
- Vermutete Ursache der Mehrdeutigkeit: Verwechslung von Lyman-Kante (121,6 nm) und Balmer-/400-nm-Kante. Beispiel: z = 3,5 und z = 0,37 legen beide Kanten auf etwa 547 nm. Passend dazu reichen fast alle mehrdeutigen Intervalle sogar unter z = 1. Das ist eine Deutung, hier nicht geprüft.

## Abweichung vom Plan
- `fluxerr_vis_unif` ist in allen 20.000 Zeilen exakt 0. Der geplante Schnitt Signal/Rauschen > 5 war nicht anwendbar und entfiel. „Hell“ bedeutet jetzt nur I_E < 24,5.
- Nach dem ersten Blick auf die Daten ergänzt: Gegenprobe mit `phz_flags = 0` und die umgekehrte Kennzahl (letzte Spalte). Alle übrigen Grenzwerte blieben unverändert.

## Auffälligkeiten
- **Nur 44 % der Zeilen haben Flag 0.** 33 % tragen Flag 10 (nicht in VIS erkannt), 23 % Flag 12 (zu schwach), 0,3 % Flag 11. Künftige Abfragen sollten `phz_flags = 0` verlangen.
- **Die `TOP`-Stichproben schwanken stärker als der statistische Fehler:** z > 3 lag in EXP-001 bei 16,2 %, hier bei 14,7 %; Median z 1,44 gegen 1,60. Die kleinen Fehlerangaben gelten nur innerhalb dieser Stichprobe.

## Frage
In EXP-001 lagen 16 % der Galaxien bei z > 3. Wie ändert sich dieser Anteil mit der Helligkeit, und wie viele dieser Werte sind schon laut Katalog mehrdeutig?

## Aufbau
Alle Helligkeiten in **einer** Abfrage laden und erst im Skript trennen. So stammen beide Gruppen aus derselben Stichprobe. Das ist nötig, weil `TOP` bei jedem Abruf andere Galaxien liefern kann (siehe EXP-001).

- **Hell:** I_E < 24,5 und Signal/Rauschen > 5 (Schnitte wie im Q1-Fachartikel, arXiv 2503.15306, Abschnitt 5.3)
- **Schwach:** alle übrigen Galaxien mit positivem VIS-Fluss

## Daten
- **Quelle:** Euclid Q1, NASA/IPAC IRSA, TAP-Dienst, ohne Anmeldung
- **Tabelle:** `euclid_q1_phz_photo_z` (kein Join nötig)
- **Umfang:** 20.000 Zeilen, 1,75 MB. Die Abfrage läuft fehlerfrei (22.12.2026).

| Spalte | Bedeutung |
|---|---|
| `phz_median` | Median der geschätzten Rotverschiebung |
| `flux_vis_unif` | VIS-Fluss in µJy, korrigiert um Staub der Milchstraße und Filterverschiebung |
| `fluxerr_vis_unif` | Fehler dazu in µJy. **Bei IRSA durchgehend 0, nicht verwendbar** |
| `phz_flags` | 0 = OK, 1 = kein naher Nachbar (NNPZ), 10 = nicht in VIS erkannt, 11 = Band fehlt, 12 = zu schwach |
| `phz_90_int1`, `phz_90_int2` | Grenzen des kleinsten Intervalls mit 90 % Wahrscheinlichkeit |

Herkunft der Namen: ESA-Datenbeschreibung für Q1 (https://euclid.esac.esa.int/dr/q1/dpdd/phzdpd/dpcards/phz_phzpfoutputcatalog.html) und IRSA-Tutorial (Schreibweise der Intervallspalten in Q1: `phz_90_int1`, in DR1: `phz_90_int_1`).

```sql
SELECT TOP 20000 phz_median, flux_vis_unif, fluxerr_vis_unif, phz_flags, phz_90_int1, phz_90_int2
FROM euclid_q1_phz_photo_z
WHERE phz_classification = 2
```

Direkter Abruf als CSV:

```
https://irsa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+TOP+20000+phz_median%2C+flux_vis_unif%2C+fluxerr_vis_unif%2C+phz_flags%2C+phz_90_int1%2C+phz_90_int2+FROM+euclid_q1_phz_photo_z+WHERE+phz_classification+%3D+2
```

Falls das Archiv eine Spalte nicht kennt: Spaltenliste abrufen und die Namen im Protokoll und im Skript anpassen.

```
https://irsa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+column_name%2C+unit%2C+description+FROM+TAP_SCHEMA.columns+WHERE+table_name+%3D+%27euclid_q1_phz_photo_z%27
```

## Ablauf für eine neue Claude-Instanz
1. Dieses Protokoll und `experimente/exp002_helligkeit.py` lesen, Skript unverändert in den Arbeitsordner schreiben.
2. CSV vom Nutzer herunterladen und anhängen lassen. Selbst abrufen nur, wenn `irsa.ipac.caltech.edu` freigegeben ist.
3. `pip install --break-system-packages numpy matplotlib`
4. `python3 exp002_helligkeit.py DATEN.csv ergebnis`
5. Diagramm ansehen, Prüfliste durchgehen, Ergebnis und Laufprotokoll ergänzen.
6. `exp002_ergebnis.json` und `exp002_histogramm.csv` unter `experimente/` im Projekt speichern. Der Nutzer sollte die CSV-Datei aufheben: Nur mit ihr ist der Lauf vollständig wiederholbar (SHA-256 steht im Ergebnis).

## Festgelegte Parameter (vor dem Blick auf die Daten)
| Parameter | Wert |
|---|---|
| Helligkeit | m = 23,9 − 2,5 · log10(Fluss in µJy) |
| Grenze hell/schwach | 24,5 mag (entspricht 0,575 µJy) |
| Mindest-Signal/Rauschen für „hell“ | 5 |
| Ferner Ausläufer | z > 3 |
| „Mehrdeutig“ | Untergrenze des 90-%-Intervalls liegt unter z = 2 |
| Klassenbreite | 0,2 in z |

## Erwartung und Deutung (vor dem Blick auf die Daten festgelegt)
1. **Helle Gruppe:** Gipfel laut Fachartikel bei z = 0,5 bis 0,8, kleiner Ausläufer bei z > 3.
2. **Schwache Gruppe:** breitere Verteilung, größerer Ausläufer.
3. **Achtung, der Vergleich allein beweist keine Fehlschätzungen:** Echte ferne Galaxien sind im Mittel ebenfalls schwach. Auch bei fehlerfreien Werten wäre der Ausläufer in der hellen Gruppe kleiner.
4. **Aussagekräftiger ist der Anteil „mehrdeutig“:** Ist er bei z > 3 hoch, lässt der Katalog für diese Galaxien selbst einen viel kleineren Abstand zu. Ist er niedrig, spricht das eher gegen erkennbare Verwechslungen. Unbemerkte Fehler sind damit nicht ausgeschlossen, denn die Intervalle können zu eng sein.

## Prüfliste
- `zeilen_gesamt` ist 20000.
- Hell + schwach = alle; die Summen in `exp002_histogramm.csv` stimmen damit überein.
- `verworfen_ohne_vis_fluss` und `phz_flags` ansehen. Bei mehr als 5 % die Ursache klären.
- Die Verteilung von „alle“ sollte EXP-001 ähneln (Median 1,44; 16 % bei z > 3). Größere Abweichungen zeigen, wie stark die `TOP`-Auswahl schwankt.
- Die helle Gruppe sollte mindestens 1.000 Galaxien enthalten, sonst Umfang erhöhen.

## Grenzen der Aussage
- Keine Zufallsstichprobe (siehe EXP-001).
- Die Helligkeit aus `flux_vis_unif` ist nicht zwingend dieselbe Messung, mit der der Fachartikel seinen Schnitt gesetzt hat. Außerdem nutzt er einen etwas anderen Filter (alles außer Sternen statt `phz_classification = 2`).
- Die angegebenen Fehler sind rein statistisch.
- Eine echte Prüfung bräuchte spektroskopische Rotverschiebungen derselben Galaxien.

## Laufprotokoll
| Datum | Daten | Hell / schwach | z > 3 hell | z > 3 schwach | Bemerkung |
|---|---|---|---|---|---|
| 22.12.2026 | synthetisch | – | – | – | Nur Funktionstest, kein Ergebnis |
| 22.12.2026 | echt, Q1, Datei des Nutzers (1.751.205 Bytes) | 4.529 / 15.471 | 5,3 % | 17,5 % | Skript 1.1, ohne Signal/Rausch-Schnitt |

## Nächster sinnvoller Schritt
EXP-003: Vergleich mit gemessenen Rotverschiebungen aus DESI-Spektren, siehe `experimente/EXP-003_Protokoll.md`. Euclids eigene Spektren eignen sich dafür nicht, weil sie den entscheidenden Bereich z < 0,9 kaum abdecken.

## Quellenangabe
Wie EXP-001: ESA Euclid Q1, DOI 10.57780/esa-2853f3b, über NASA/IPAC IRSA.
