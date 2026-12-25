# EXP-003: Wo liegen Galaxien wirklich, die Euclid bei z > 3 einordnet?

**Status (22.12.2026):** Mit echten Daten durchgeführt. Dazu eine explorative Zusatzauswertung (Sternumgebung).

## Ergebnis
**Hauptauswertung (vorab festgelegt)**
- Von 41.907 DESI-Galaxien im Feld ordnet Euclid **15** fälschlich bei z > 3 ein: 0,036 % (95-%-Bereich 0,020 bis 0,059 %).
- Erwartung 1 (kleiner Anteil): bestätigt, der Anteil ist sogar viel kleiner als gedacht.
- Erwartung 2 (Verwechslung von Lyman- und 400-nm-Kante): **nicht bestätigt.** Nur 3 von 15 liegen auf der Kantenlinie (20 %; bei zufälliger Paarung 13,5 %). Das wahre z liegt im Median bei 0,90, also eher oberhalb des vorhergesagten Bereichs 0,2 bis 0,8. Weil weniger als 20 Fälle vorliegen, ist das keine Widerlegung.
- Erwartung 3 (Katalog warnt in mindestens der Hälfte der Fälle): **nicht erfüllt.** Nur in 4 von 15 Fällen (27 %) enthält das 90-%-Intervall den wahren Wert.
- Alle 6 getroffenen Quasare sind wirklich fern (DESI z = 2,98 bis 3,52), Euclids Schätzung passt gut dazu.

**Zusatz (explorativ, erst nach Sicht der Daten entstanden)**
- Um die 30.427 DESI-Sterne häufen sich die angeblichen z > 3-Galaxien stark: 17-fache Dichte bei 2 bis 3″, 26-fach bei 3 bis 4″, 18-fach bei 4 bis 5″, normal ab 7″. Um DESI-Galaxien gibt es keine Häufung.
- 6.818 der 45.455 Quellen liegen näher als 10″ an einem DESI-Stern, zufällig wären etwa 1.160 zu erwarten. Überschuss: rund 5.700 Quellen oder **12 % der Liste**. Wahrscheinlich sind es Bildartefakte (Beugungsstrahlen, Halos) oder durch Sternlicht verfälschte Messungen. DESI enthält nicht alle Sterne des Feldes, der wahre Anteil kann höher sein.

**Was daraus folgt**
- Bei Galaxien, wie DESI sie misst (hell, gezielt ausgewählt), ist die Fehleinordnung bei z > 3 sehr selten.
- Ein merklicher Teil der z > 3-Liste stammt nicht von verwechselten Galaxien, sondern aus der Umgebung von Sternen.
- Für den großen Rest der Liste (Median 23,7 mag) bleibt offen, wie viele wirklich fern sind.

**Versäumnis:** Der Katalog hat für solche Artefakte eigene Warnfelder in der Tabelle `euclid_q1_mer_catalogue` (`spurious_flag`, `det_quality_flag`). Sie wurden nicht abgefragt; `phz_flags = 0` filtert sie offenbar nicht heraus. Andere Q1-Arbeiten verlangen `SPURIOUS_FLAG = 0`. Das betrifft auch EXP-001 und EXP-002.

**Zur Kontrolle auf Zufallstreffer:** Die Verschiebung um 30″ ergab 11,8 erwartete Zufallstreffer. Das überschätzt sie, denn die verschobenen Positionen treffen auch auf Sternumgebungen, und am wahren Ort verdeckt das DESI-Objekt selbst zufällige Nachbarn. Im Ring 0,5 bis 1,0″ (dreifache Fläche) liegen nur 2 Quellen, zu erwarten ist also weniger als 1 Zufallstreffer. Der mittlere Abstand der Treffer beträgt 0,1″. Die Treffer gelten daher als echt.

## Frage
1. Welcher Anteil der Galaxien mit bekannter, kleiner Rotverschiebung landet bei Euclid fälschlich bei z > 3?
2. Folgen diese Fehler dem Muster einer Verwechslung von Lyman-Kante (121,6 nm) und 400-nm-Kante?
3. Warnt der Katalog, enthält also das 90-%-Intervall den wahren Wert?

## Warum DESI und nicht Euclids eigene Spektren
- Euclids Spektren sind laut Q1-Fachartikel (arXiv 2503.15308) nur bei z = 0,9 bis 1,8 brauchbar (Hα-Linie). Bei 0,1 < z < 0,9 stimmen nur 8 % der Werte.
- Die vermutete Verwechslung betrifft aber wahre z von etwa 0,2 bis 0,8: (1 + z_falsch) = 3,29 · (1 + z_wahr). Aus z = 0,22 bis 0,82 wird z = 3 bis 5.
- DESI (bodengebundener Spektrograf) misst Galaxien von z = 0 bis 1,6 und Quasare darüber hinaus. Es überlappt nur mit dem Euclid-Nordfeld (EDF-N).

## Daten
### A) Euclid Q1, NASA/IPAC IRSA
Alle als Galaxie eingestuften Quellen im Nordfeld mit z > 3, Flag 0 und Helligkeit < 24 mag (Fluss > 0,912 µJy). Grob geschätzt 30.000 Zeilen, 3 MB.

```sql
SELECT object_id, phz_median, flux_vis_unif, phz_90_int1, phz_90_int2
FROM euclid_q1_phz_photo_z
WHERE object_id BETWEEN 2600000000000000000 AND 2800000000000000000
  AND phz_classification = 2 AND phz_flags = 0
  AND phz_median > 3 AND flux_vis_unif > 0.912
```

**Weg 1, Hintergrundmodus (async, bis zu 3 Tage Rechenzeit), ganzes Nordfeld:**
```
https://irsa.ipac.caltech.edu/TAP/async?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&PHASE=RUN&QUERY=SELECT+object_id%2C+phz_median%2C+flux_vis_unif%2C+phz_90_int1%2C+phz_90_int2+FROM+euclid_q1_phz_photo_z+WHERE+object_id+BETWEEN+2600000000000000000+AND+2800000000000000000+AND+phz_classification+%3D+2+AND+phz_flags+%3D+0+AND+phz_median+%3E+3+AND+flux_vis_unif+%3E+0.912
```
1. Link **einmal** öffnen. Die Antwort enthält eine Auftragsnummer, z. B. `…/TAP/async/10`.
2. Status: `https://irsa.ipac.caltech.edu/TAP/async/<NUMMER>/phase` zeigt QUEUED, EXECUTING, COMPLETED, ERROR oder ABORT.
3. Bei COMPLETED: `https://irsa.ipac.caltech.edu/TAP/async/<NUMMER>/results/result` lädt die Datei.

**Weg 1 hat am 22.12.2026 funktioniert:** Rechenzeit 99 Sekunden, 45.455 Zeilen, 4.000.099 Bytes. Geprüft: keine doppelten IDs, das Nordfeld ist lückenlos abgedeckt (rund 24 Quadratgrad, RA 262,1° bis 276,9°, Dek 63,1° bis 68,8°). Damit ist auch bestätigt, dass die `object_id` in Q1 die Position enthält.

**Weg 2, Ausweichlösung (sync, höchstens 5 Minuten), nur Streifen RA 268° bis 271°, geschätzt ein Viertel des Feldes:**
```
https://irsa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+object_id%2C+phz_median%2C+flux_vis_unif%2C+phz_90_int1%2C+phz_90_int2+FROM+euclid_q1_phz_photo_z+WHERE+object_id+BETWEEN+2680000000000000000+AND+2710000000000000000+AND+phz_classification+%3D+2+AND+phz_flags+%3D+0+AND+phz_median+%3E+3+AND+flux_vis_unif+%3E+0.912
```
Das Skript funktioniert auch damit, weil es nur DESI-Objekte in der Nähe von Euclid-Quellen zählt.

**Fehlversuch (22.12.2026):** Die erste Fassung (sync, `object_id > 0`) brach mit „CANCELLED … DUE TO TIME LIMIT“ ab. In dieser Tabelle sind laut `TAP_SCHEMA` nur `object_id` und `cntr` indiziert; Filter auf andere Spalten sind langsam. Da die `object_id` mit der Rektaszension beginnt, wirkt ein ID-Bereich wie eine Eingrenzung auf einen Himmelsstreifen.

**Position ohne Join:** Die `object_id` enthält die Koordinaten: Vorzeichen = Vorzeichen der Deklination, die letzten neun Ziffern = |Dek| · 10⁷, davor RA · 10⁷. An zwei DR1-Objekten bestätigt (−907493948451478476 → RA 90,7493948°, Dek −45,1478476°; −516579318266810311 → RA 51,6579318°, Dek −26,6810311°). Für Q1 angenommen. Das Skript prüft, ob die Positionen im Nordfeld liegen. Der ID-Bereich 2,60 bis 2,80 · 10¹⁸ entspricht RA 260° bis 280° am Nordhimmel.

### B) DESI DR1, NOIRLab Astro Data Lab
Alle Spektren ohne Warnung in einem Rechteck um das Nordfeld. Größe geschätzt einige MB.

```sql
SELECT targetid, mean_fiber_ra, mean_fiber_dec, z, deltachi2, spectype
FROM desi_dr1.zpix
WHERE mean_fiber_ra BETWEEN 260 AND 280 AND mean_fiber_dec BETWEEN 62 AND 70 AND zwarn = 0
```
```
https://datalab.noirlab.edu/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+targetid%2C+mean_fiber_ra%2C+mean_fiber_dec%2C+z%2C+deltachi2%2C+spectype+FROM+desi_dr1.zpix+WHERE+mean_fiber_ra+BETWEEN+260+AND+280+AND+mean_fiber_dec+BETWEEN+62+AND+70+AND+zwarn+%3D+0
```
Geprüft am 22.12.2026: Dienst antwortet ohne Anmeldung, Tabelle und alle Spaltennamen vorhanden. Die Abfrage läuft fehlerfrei: 130.886 Zeilen, 12.842.943 Bytes.

## Ablauf für eine neue Claude-Instanz
1. Dieses Protokoll und `experimente/exp003_spektren.py` lesen, Skript unverändert speichern.
2. Beide CSV-Dateien vom Nutzer herunterladen und anhängen lassen.
3. `pip install --break-system-packages numpy scipy matplotlib`
4. `python3 exp003_spektren.py EUCLID.csv DESI.csv ergebnis`
5. Prüfliste durchgehen, Diagramm ansehen, Ergebnis und Laufprotokoll ergänzen.
   Zusatz: `python3 exp003_sternumgebung.py EUCLID.csv DESI.csv ergebnis` (braucht `exp003_spektren.py` im selben Ordner).
6. `exp003_ergebnis.json` und `exp003_paare.csv` im Projekt unter `experimente/` speichern.

## Festgelegte Parameter (vor dem Blick auf die Daten)
| Parameter | Wert |
|---|---|
| Suchradius | 0,5 Bogensekunden |
| Kontrolle auf Zufallstreffer | DESI-Positionen um 30″ in vier Richtungen verschoben, Mittelwert |
| Verlässliches DESI-Spektrum | `zwarn = 0` und `deltachi2 > 40`; bei mehreren Spektren das mit dem höchsten Wert |
| DESI-Objekt „im Feld“ | Euclid-Quelle aus Datei A näher als 180″ |
| Fehlschätzung | DESI-Galaxie mit z < 2, Euclid z > 3 |
| Wirklich fern | DESI z > 2,5 |
| „Auf der Kantenlinie“ | (1 + z_Euclid) weicht höchstens 10 % von 3,29 · (1 + z_DESI) ab |
| Vergleichswert dazu | gleiche Rechnung bei zufällig gemischten Paaren |

## Erwartung (vor dem Blick auf die Daten festgelegt)
1. Der Anteil falsch eingeordneter Galaxien ist klein (wenige Prozent oder weniger), denn DESI misst vor allem helle Galaxien.
2. Stimmt die Kantenerklärung, häufen sich die Fehler bei wahrem z = 0,2 bis 0,8 und liegen deutlich öfter auf der Kantenlinie als bei zufälliger Paarung.
3. Das 90-%-Intervall enthält bei mindestens der Hälfte der Fehler den wahren Wert (EXP-002: 52 % der hellen Fälle mit Flag 0 waren mehrdeutig).

## Was das Experiment nicht zeigen kann
- **Es liefert nicht den Anteil falscher Werte unter allen Galaxien mit z > 3.** DESI kann normale Galaxien jenseits von z = 1,6 kaum messen. Unter den Treffern überwiegen deshalb zwangsläufig nahe Galaxien. „90 % der Treffer sind nah“ hieße nicht „90 % aller z > 3 sind falsch“.
- Belastbar ist nur die umgekehrte Richtung: welcher Anteil der DESI-Galaxien bei z > 3 landet. Auch das ist eine Untergrenze: Im Nenner stehen DESI-Galaxien, die in Datei A wegen Flag, Klasse oder Helligkeit gar nicht auftauchen können.
- DESI bevorzugt helle Galaxien und bestimmte Typen. Für schwache Galaxien (> 24 mag) sagt der Test nichts.

## Prüfliste
- Datei A: Kopfzeile stimmt, 45.455 Zeilen (Weg 1) bzw. grob ein Viertel davon (Weg 2). Weg im Laufprotokoll vermerken.
- Treffer deutlich mehr als `erwartete_zufallstreffer`. Sonst stimmt die Positionsberechnung nicht.
- Abstände in `exp003_paare.csv` häufen sich bei kleinen Werten.
- Bei weniger als 20 Fehlschätzungen keine Aussage über Muster treffen.

## Laufprotokoll
| Datum | Daten | DESI-Galaxien im Feld | Fehlschätzungen | auf Kantenlinie | Bemerkung |
|---|---|---|---|---|---|
| 22.12.2026 | synthetisch | – | – | – | Nur Funktionstest: 107 von 107 eingebauten Fehlern gefunden |
| 22.12.2026 | echt, Euclid Q1 (Weg 1) und DESI DR1 | 41.907 | 15 | 3 | Prüfliste erfüllt außer „mindestens 20 Fehlschätzungen“ |

## Nächster sinnvoller Schritt
EXP-004: Euclid-Abfrage mit den Warnfeldern aus `euclid_q1_mer_catalogue` wiederholen und prüfen, ob die Häufung um Sterne verschwindet und wie stark die z > 3-Liste schrumpft. Entscheidend ist `spurious_flag`: Die Sternmasken in `det_quality_flag` decken laut arXiv 2503.15305 nur sehr helle Sterne bis etwa 8 mag ab.

**Nachtrag zur Kantenverwechslung:** Der Q1-Fachartikel (arXiv 2503.15306, Abschnitt 5.2) führt Fehler bei schwachen Quellen auf die Verwechslung von Balmer- und Lyman-Kante zurück, in beide Richtungen. Unser DESI-Test erfasst schwache Quellen kaum und widerspricht dem nicht.

## Zusammenfassendes Paper
„Wie verlässlich ist ‚z > 3‘ im Euclid-Katalog?“ (22.12.2026): [wie-verlaesslich-ist-z-ueber-3.pdf](wie-verlaesslich-ist-z-ueber-3.pdf)
Diagrammdaten: `exp002_nach_helligkeit.csv`, `exp003_paare.csv`, `exp003_sternumgebung.json`.

## Quellenangabe
- Euclid Q1: DOI 10.57780/esa-2853f3b, über NASA/IPAC IRSA
- DESI DR1: Lizenz CC BY 4.0, Zitier- und Danksagungstext erforderlich (siehe https://datalab.noirlab.edu/desi/)
