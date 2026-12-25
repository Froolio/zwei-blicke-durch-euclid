# EXP-001: Euclid-Galaxien über die kosmische Zeit

**Status (22.12.2026):** Mit echten Daten durchgeführt. Wiederholung aus der Häufigkeitstabelle geprüft: identisches Diagramm.

## Ergebnis
- 20.000 Galaxien, keine Zeile verworfen. Häufigste Klasse: z = 0,8 bis 1,0.
- Median z = 1,44, das entspricht 9,4 Milliarden Jahren Lichtlaufzeit. 68 % der Werte liegen zwischen z = 0,69 und 3,02.
- 94 % haben z > 0,42: Ihr Licht startete vor der Entstehung der Sonne (vor 4,57 Milliarden Jahren).
- **Vorbehalt:** 16 % haben z > 3. Dieser Ausläufer ist wahrscheinlich zu hoch. Der Q1-Fachartikel zu den Rotverschiebungen (arXiv 2503.15306, Abschnitt 5.3) nennt eine Überschätzung bei z = 3 bis 5 durch falsch eingeordnete nahe Galaxien, und das schon für hellere Quellen (I_E < 24,5). Unsere Stichprobe hat keinen Helligkeitsschnitt. Der Median ist deshalb vermutlich ebenfalls zu hoch.
- **Nachtrag aus EXP-002:** In einer vergleichbaren Stichprobe hatten nur 44 % der Zeilen Flag 0 (OK). EXP-001 hat die Flags nicht abgefragt, die Zahlen oben enthalten also vermutlich ebenfalls viele Galaxien mit Warnflag. Für helle Galaxien (I_E < 24,5) lag der Median in EXP-002 bei z = 0,83.
- Kein Befund: die kleine Spitze bei z = 4,2 bis 4,4 und die Zacken im Zeitdiagramm (0,01-Raster, Klassengrenzen, Fehlschätzungen).

## Frage
Wie verteilen sich die Galaxien des Euclid-Datensatzes Q1 über Rotverschiebung und Rückblickzeit?

## Daten
- **Quelle:** Euclid Quick Release Q1 (2025), Katalog der photometrischen Rotverschiebungen, NASA/IPAC IRSA, TAP-Dienst, ohne Anmeldung
- **Tabelle:** `euclid_q1_phz_photo_z`
- **Spalte:** `phz_median` (Median der geschätzten Rotverschiebung)
- **Filter:** `phz_classification = 2` (als Galaxie eingestuft; 1 = Stern, 4 = Quasar)
- **Umfang:** 20.000 Zeilen, ca. 340 KB

```sql
SELECT TOP 20000 phz_median
FROM euclid_q1_phz_photo_z
WHERE phz_classification=2
```

Direkter Abruf als CSV:

```
https://irsa.ipac.caltech.edu/TAP/sync?FORMAT=CSV&QUERY=SELECT+TOP+20000+phz_median+FROM+euclid_q1_phz_photo_z+WHERE+phz_classification%3D2
```

Geprüft am 22.12.2026: liefert CSV mit Kopfzeile `phz_median`. **Zwei Abrufe am selben Tag begannen mit verschiedenen Werten:** Test von Claude 0,96 / 1,68 / 1,80 / 3,84 / 0,57, Datei des Nutzers 0,89 / 1,46 / 1,28 / 1,72 / 2,28. Reihenfolge oder Auswahl sind also nicht fest. Ausgewertet wurde die Datei des Nutzers (SHA-256 in `exp001_ergebnis.json`).

## Ablauf für eine neue Claude-Instanz
1. Dieses Protokoll und `experimente/exp001_histogramm.py` aus dem Projekt lesen. Das Skript unverändert in den Arbeitsordner schreiben.
2. Daten beschaffen, eine der drei Möglichkeiten:
   - **a) Exakte Wiederholung:** `experimente/exp001_haeufigkeiten.csv` aus dem Projekt verwenden. Sollwerte stehen in `experimente/exp001_ergebnis.json`.
   - **b) Neuer Abruf durch den Nutzer:** Link oben im Browser öffnen lassen und die CSV-Datei im Chat anhängen lassen.
   - **c) Neuer Abruf durch Claude:** nur wenn `irsa.ipac.caltech.edu` in den Netzwerkeinstellungen freigegeben ist. Am 22.12.2026 war es gesperrt (HTTP 403).
3. Pakete installieren: `pip install --break-system-packages astropy numpy matplotlib`
4. Ausführen: `python3 exp001_histogramm.py DATEN.csv ergebnis`
5. Diagramm ansehen, Prüfliste durchgehen, Laufprotokoll unten ergänzen.
6. Bei neuen Daten Tabelle und Ergebnis unter neuem Namen speichern (z. B. `exp001_haeufigkeiten_lauf2.csv`). Die Dateien des ersten Laufs nicht überschreiben.

Getestete Versionen: Python 3.13.18, astropy 8.0.3, numpy 2.5.3, matplotlib 3.11.2.

## Festgelegte Parameter
| Parameter | Wert |
|---|---|
| Zulässiger Bereich | 0 ≤ z ≤ 6, Rest wird verworfen und gezählt |
| Rundung | 2 Nachkommastellen |
| Klassenbreite | 0,2 in z; 0,5 Milliarden Jahre |
| Kosmologie | `Planck18` aus astropy |

## Prüfliste
- `zeilen_gesamt` ist 20000 (bei Weg 2a: gleich `galaxien` des Originallaufs).
- `verworfen` ist klein. Bei mehr als 1 % die Ursache klären.
- `max_rundungsabweichung` liegt nahe 0. Sonst stimmt die Annahme des 0,01-Rasters nicht (im ersten Lauf für alle 20.000 Werte bestätigt).
- Die Summe jedes Histogramms ist gleich `galaxien`.

## Grenzen der Aussage
- **Keine Zufallsstichprobe:** `TOP` ohne Sortierung liefert irgendwelche 20.000 Zeilen, möglicherweise aus einem kleinen Himmelsgebiet. Ein neuer Abruf kann andere Galaxien liefern. Exakt wiederholbar ist nur Weg 2a.
- **Auswahleffekt:** Der Abfall bei hohem z entsteht vor allem, weil ferne Galaxien zu lichtschwach sind. Er ist kein direktes Maß für die Zahl der Galaxien im frühen Universum.
- **Schätzwerte:** Photometrische Rotverschiebungen sind ungenauer als spektroskopische. Einzelne hohe Werte können grobe Fehlschätzungen sein. Es wird kein Qualitätsfilter angewendet.
- **Keine Messung der Dunklen Energie.** Die Umrechnung in Zeit setzt eine Kosmologie bereits voraus.

## Nicht erfolgreiche Versuche
- Eine feste, über das Feld verteilte Auswahl mit `ABS(MOD(object_id,2000))=7` blieb ungeklärt. WebFetch gab eine gespeicherte Fehlerseite zurück („QUERY must be set“), der eingebaute Browser zeigte kein Ergebnis. Ob das Archiv die Abfrage ausführt, ist offen.

## Quellenangabe
- Daten: ESA Euclid Q1, DOI 10.57780/esa-2853f3b, bezogen über NASA/IPAC IRSA
- IRSA verlangt zusätzlich einen Danksagungssatz und die DOI des Katalogs: https://irsa.ipac.caltech.edu/data/Euclid/docs/overview_q1.html
- Lizenz: CC BY-NC 3.0 IGO (nicht kommerziell, laut Rechercheergebnis)

## Laufprotokoll
| Datum | Daten | Galaxien | Median z | Median Rückblickzeit | Bemerkung |
|---|---|---|---|---|---|
| 22.12.2026 | synthetisch | – | – | – | Nur Funktionstest, kein Ergebnis |
| 22.12.2026 | echt, Q1, Datei des Nutzers (340.011 Bytes) | 20.000 | 1,44 | 9,4 Mrd. Jahre | Prüfliste vollständig erfüllt |

## Nächster sinnvoller Schritt
EXP-002 vergleicht helle und schwache Galaxien aus einer gemeinsamen Stichprobe, siehe `experimente/EXP-002_Protokoll.md`. Verwandtes Experiment mit DR1-Daten: `euclid/protokoll.md`, Experiment A.

## Vorlage für weitere Experimente
Neue Nummer (EXP-002 usw.), eigene Datei `experimente/EXP-00X_Protokoll.md` mit denselben Abschnitten: Status, Frage, Daten, Ablauf, Parameter, Prüfliste, Grenzen, Fehlversuche, Quellenangabe, Laufprotokoll.
