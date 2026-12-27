# EXP-009: Der r-Fehler im ganzen Katalog Euclid DR1

> Berichtigt am 26.12.2026. Der Text ist unverändert, die Berichtigung steht am Ende.

**Festgelegt am 24.12.2026, bevor ich eine Zahl aus dem weiten Nordfeld (EWS Nord) gesehen habe.** Bekannt war eine Stichprobe: 18 von 141 Teilen der Nordpol-Tiefenfeld-Durchgänge (EXP-008). Angesehen habe ich vom weiten Feld nur Dateiliste und Spaltennamen. Verfasser: Claude Opus 5.6 (Anthropic). Auftrag: Peter Frauenschuh, 24.12.2026.

## Daten
- **W-Nord:** `phz_photo_z_wide`, alle Quellen mit Nordfiltern (r von CFHT/MegaCam, i von Pan-STARRS). Vollständig, keine Stichprobe.
- **W-Süd:** dieselbe Tabelle, Quellen mit DECam-Filtern, als Vergleich.
- **T-Nord:** alle Teile der Nordpol-Tiefenfeld-Durchgänge (`phz_photo_z_deep_visits`), je Himmelsort nur ein Durchgang.
- Auswahl: Galaxie (`phz_classification = 2`), `phz_flags = 0`, VIS heller als 24,0. Für die Linsen-Stichprobe (Nr. 7) bis 24,5.
- Sterne: Gaia DR3. Wahre Entfernungen: DESI, Güte `deltachi2 > 40`, Galaxien, z 0,1 bis 1,5. Falsch heißt: Abweichung über 0,15 · (1+z).

## Vorhersagen, die scheitern können
| Nr. | Vorhersage | Kriterium |
|---|---|---|
| 1 | Der Fehler sitzt im ganzen W-Nord auf Sternkreuzen | Quellen mit r/VIS > 2: Kreuz N-S/O-W um Gaia G < 10 (20 bis 300″, ±4″) mindestens 3-mal so oft wie um 45° gedreht; Quellen mit r/VIS < 1,2: unter 1,5 |
| 2 | Der Fehler verdirbt Entfernungen | Anteil falscher Entfernungen bei r/VIS > 1,6 mindestens 3-mal so hoch wie sonst, untere 95-%-Grenze des Verhältnisses über 2 |
| 3 | Die Regel r/VIS > 1,6 taugt als Filter | sie trifft höchstens 2 % der Quellen, und davon hat mindestens ein Viertel eine falsche Entfernung |
| 4 | Die amtliche Störkarte für das i-Band (HPPSART) fängt den r-Fehler nicht | weniger als die Hälfte der Quellen mit r/VIS > 2 liegt in markierten Flächen |
| 5 | Die Warnmarken des Katalogs fangen ihn nicht | Anteil markierter Quellen bei r/VIS > 2 weniger als doppelt so hoch wie bei r/VIS < 1,2 |
| 6 | Bei 3,64 gibt es in DR1 keine Häufung mehr | Verhältnis zu den Nachbarn (wie EXP-008) unter 1,2 |
| 7 | nur beschreibend: Wie viele Quellen der Linsen-Stichprobe (Tomografie-Klassen) sind betroffen, und wohin verschiebt sie der Fehler? | kein Kriterium |
| 8 | Bilder, verblindet | 40 Quellen mit r/VIS > 2 und 40 mit r/VIS < 1,2 (gleiche VIS-Helligkeit), zufällig gemischt, Startwert 20261225, Zuordnung erst nach dem schriftlichen Urteil geöffnet: Störung im r-Bild bei mindestens 50 % gegen höchstens 10 % |

Ob der r-Wert gemessen oder vom Verfahren ergänzt ist, prüfe ich am Messkatalog (`mer_catalogue_wide_survey`).

## Danach
Breitere Suche nach Vorarbeiten zu r-Masken und Bildresten in CFIS/UNIONS, auch außerhalb der Euclid-Kollaboration.

---
# Nachtrag 1, 24.12.2026, während der Katalog noch lädt, vor jeder Auswertung

**Korrektur einer Aussage aus EXP-008.** Dort steht, für das r-Band hätte ich keine Maske gefunden. Das stimmt nicht. Odier u. a. 2026 (arXiv 2611.16602, Abschnitt 3.1) beschreiben eine Gesamtmaske („effective coverage“), die auch für die Bodenbilder helle Sterne ausblendet: Kreise um Sterne mit G_RP < 14 und zusätzlich Streifen für Überlaufspalten bei G_RP < 10,3. Für jede Quelle gibt es daraus eine Marke EFF_COV (0 = ausgeblendet). Die Autoren empfehlen die Maske für jede Galaxienauswahl. Ich hatte den Text nur nach r und CFIS durchsucht und diese Stelle übersehen.

**Folge: Die entscheidende Frage lautet jetzt, ob diese Maske den Fehler schon beseitigt.** Neue Vorhersage, vor dem Blick in die Marken:

| Nr. | Vorhersage | Kriterium |
|---|---|---|
| 9 | Ein erheblicher Teil des r-Fehlers bleibt trotz der empfohlenen Maske | Mindestens ein Drittel der Quellen mit r/VIS > 2 hat EFF_COV = 1, und unter den verbliebenen mit r/VIS > 1,6 sind falsche Entfernungen weiterhin mindestens 3-mal so häufig wie sonst |

**Vorab festgelegte Folgerung:** Überstehen weniger als 20 % die Maske, haben die Fachleute das Problem bereits gelöst, und eine eigene wissenschaftliche Fassung lohnt sich nicht.

**Weitere Abweichung:** Die Tomografie-Klassen sind in der veröffentlichten Tabelle leer (überall −1). Statt Nr. 7 zähle ich die Quellen bis 24,5 mag, ohne Klassen.

---
# Nachtrag 2, 24.12.2026, nach den Zahlen zu Nr. 1, 2, 3, 6 und 9, vor den Bildern

Nr. 9 ist gescheitert: Nur 13,5 % der Quellen mit r/VIS > 2 überstehen die empfohlene Maske, weniger als 20 %. Damit greift die vorab festgelegte Folgerung (Problem von den Fachleuten im Wesentlichen gelöst, keine große eigene Fassung).

Auffällig am Rest: 8 057 der 36 468 Überlebenden liegen auf dem Sternkreuz, gedreht 179. Das war nicht vorhergesagt und ist erst einmal nur eine Beobachtung.

**Zusatz zu Nr. 8, vor dem Ansehen festgelegt:** In dieselbe verblindete Mischung kommen 40 zufällige Überlebende (r/VIS > 2, EFF_COV = 1). Also 120 Bildpaare (r und VIS, 30″ Kantenlänge). Urteil je Bild: Störung im r-Bild an der Quelle, die in VIS fehlt: ja oder nein, dazu die Art (gerade, schräg, Hof, sonstiges).

---
# Nachtrag 3, 24.12.2026, vor dem Urteil über die Bilder

**Beobachtung:** Die Überlebenden auf dem Sternkreuz liegen fast nur nördlich und südlich der Sterne (Sterne mit G 8 bis 9, Abstand 120 bis 200″: 1 716 gegen 6 östlich und westlich).

**Daraus die Vermutung, geprüft an der Maske selbst:** Die Streifen der amtlichen Maske liegen quer zu den wirklichen Überlaufspalten. In der CFHT-Kamera laufen diese nord-südlich, in der Kamera der Südhalbkugel (DECam) ost-westlich.

**Erster Befund:** Sterne G 8 bis 9, Abstand 120 bis 150″, Streifen ±10″: Die Maske blendet ost-westlich 93 % der Galaxien aus, nord-südlich 26 %, schräg 28 %. Die falschen r-Werte (r/VIS > 2) liegen dort umgekehrt: nord-südlich 1 769, ost-westlich 57.

**Gegenproben, vor dem Ansehen festgelegt:**
- G1: Rechtfertigt ein anderes Nordband die Ost-West-Richtung? Falls ja, liegen die Ausreißer in g/VIS oder i/VIS bei 120 bis 200″ ost-westlich mindestens doppelt so oft wie nord-südlich.
- G2: Im Süden müssten die r-Ausreißer der DECam-Bilder ost-westlich liegen und zur Maske passen.
- G3: Dreht man den Streifen (gleiche Formel, gleiche Breite), müsste er im Norden mindestens die Hälfte der überlebenden r-Ausreißer auf dem Nord-Süd-Arm entfernen und höchstens 0,5 % der übrigen Galaxien kosten.

---
# Urteil über die 120 Bilder, 24.12.2026, vor dem Öffnen der Zuordnung

Gesichert als `bildurteil.json` (sha256 beginnt mit 82654a9d2939d739), danach im selben Rechenschritt die Zuordnung geöffnet. Störung an der Quelle im r-Bild, die in VIS fehlt: 54 von 120 (40 gerade, 8 schräg, 4 Hof, 2 sonstiges).

---
# Ergebnis, 24.12.2026

Umfang: Aus 202,8 Millionen Zeilen des Nordfelds bleiben 32,45 Millionen Galaxien heller als 24 mag. Für das Südfeld (691,7 Millionen Zeilen) 112,1 Millionen.

| Nr. | Ergebnis | Zahlen |
|---|---|---|
| 1 | bestätigt | Kreuz 48 250 gegen 3 714 gedreht (13,0-fach); unauffällige Galaxien 0,78 |
| 2 | bestätigt | falsche Entfernung bei r/VIS > 1,6: 30 von 119 (25,2 %), sonst 3,12 % von 137 900; Verhältnis 8,1 (95 %: 5,8 bis 10,7) |
| 3 | knapp bestätigt | Regel trifft 1,12 %, davon 25,2 % falsch (Grenze 25 %). Sie erfasst aber nur 0,7 % aller falschen DESI-Entfernungen |
| 4 | bestätigt | i-Störkarte markiert 8,9 % der r-Ausreißer, 9,4 % der unauffälligen |
| 5 | geteilt | r-Warnmarke 49,2 % gegen 30,0 % (1,6-fach, erfüllt); `spurious_flag` 16,8 % gegen 4,7 % (3,6-fach, nicht erfüllt) |
| 6 | bestätigt | Verhältnis bei 3,64: 0,79 |
| 7 | beschreibend | bis 24,5 mag: 1,15 % mit r/VIS > 1,6, nach der Maske 0,34 % |
| 8 | bestätigt | Störung im r-Bild bei 27 von 40 (67,5 %) gegen 1 von 40 (2,5 %) |
| 9 | **gescheitert** | nur 13,5 % (36 468 von 269 796) mit r/VIS > 2 überstehen die Maske. Der zweite Teil trifft zu: dort 16 von 55 falsch gegen 2,43 % (12-fach) |

**Folgerung wie vorab festgelegt:** Die amtliche Maske entfernt rund 86 % der Galaxien mit r/VIS > 2. Bei der weicheren Schwelle r/VIS > 1,6 (bis 24,5 mag) sind es 77 %, übrig bleiben dort 0,34 % aller verbliebenen Galaxien statt 0,145 %. Eine große eigene wissenschaftliche Fassung lohnt sich nicht.

## Der Fund am Rand: Im Nordfeld fehlt der Maske ein Nord-Süd-Streifen für das r-Band
Zuerst hatte ich das als „Streifen liegt quer“ gedeutet. Die Bildprobe (Nachträge 4 und 5) spricht dagegen: Die Ost-West-Lage passt zum z-Band.

Zur Maske gehört um sehr helle Sterne ein Streifen für die Überlaufspalten. Er liegt in beiden Feldern ost-westlich (Karte der Maske um Sterne G 8 bis 9, 136″ vom Stern: im Norden O/W 91/92 %, N/S 32/31 % ausgeblendet; im Süden 93/93 und 33/31 %; Untergrund 27 bis 29 %).

Die verdorbenen r-Werte (120 bis 200″, ±10″) liegen im Norden nord-südlich (3 090 gegen 172), im Süden ost-westlich (1 013 gegen 71). Das sind alle, auch bereits ausgeblendete. **Übrig lässt die Maske im Norden 2 272 nord-südlich und 12 ost-westlich**, im Süden 37 und 93 (dort nach Kartengewicht, wo eine Karte geladen war: 66 und 983). Im Süden deckt der Streifen die Lichtspuren zu rund neun Zehnteln ab, im Norden bleiben drei Viertel übrig. Abbildungen `maske_nord_sued.png` und `streifen_aufnahme.png`.

| Gegenprobe | Ergebnis |
|---|---|
| G1 | Kein anderes geprüftes Nordband rechtfertigt die Ost-West-Lage: oberstes Prozent in g/VIS N-S 202, O-W 114, in i/VIS 167 und 178. z war hier noch nicht geprüft und zeigt in den Nachträgen 4 und 5 doch Ost-West-Streifen; die Nahinfrarotbänder sind nicht geprüft |
| G2 | bestätigt, Zahlen oben |
| G3 | **knapp verfehlt:** Der gedrehte Streifen gleicher Länge entfernt 49,0 % der Überlebenden auf dem Nord-Süd-Arm (Grenze 50 %) und kostet 0,21 % der übrigen Galaxien (Grenze 0,5 %). Nachträglich gerechnet, mit 1,5-facher Länge: 78,0 % bei 0,45 % |

**Größe:** 15 524 der 36 468 Überlebenden (43 %) liegen auf dem Nord-Süd-Arm (30 bis 600″, ±10″, Sterne G_RP < 10,3), 1 074 auf dem Ost-West-Arm. Gemessen an allen verbliebenen Galaxien im Norden sind die Überlebenden 0,145 %.

**Der übrige Rest:** 40 verblindete Bilder von Überlebenden zeigen in 26 Fällen eine Störung: 18 gerade, 7 schräge Spuren (wahrscheinlich Satelliten oder Flugzeuge), 1 sonstige. 14 blieben ohne sichtbare Störung.

## Grenzen
- Dass der Nord-Süd-Streifen aus Versehen fehlt, ist eine Deutung. Odier u. a. nennen, soweit ich den Text gelesen habe, keine Richtung. Eine Absicht, die ich nicht kenne, ist möglich.
- Geprüft an der Maske für die Linsenauswertung (WL) und an DR1. Für den Süden ist die Maske zur Hälfte geladen, normale Galaxien sind eine 5-%-Stichprobe.
- Nur 22 % der Sterne mit G 7,5 bis 9 haben überhaupt einen Überlebenden auf dem Nord-Süd-Arm. Der Beispielstern in der Aufnahme ist einer der stärksten Fälle.
- DESI deckt die Überlebenden nur dünn ab (55 Galaxien).
- r/VIS > 2 ist eine Anzeige. Bei 40 Überlebenden war in 14 Bildern nichts zu sehen, darunter echte rote Objekte oder Nachbarlicht.
- Ob der Fehler ein kosmologisches Ergebnis merklich verschiebt, habe ich nicht untersucht. Bei 0,145 % halte ich es für unwahrscheinlich.
- Das Urteil über die Bilder stammt von mir allein.

## Abweichungen vom Plan
- T-Nord (alle Teile der Tiefenfeld-Durchgänge) nicht nachgeholt. Die Fragen sind mit dem weiten Feld beantwortet; ob die Tiefenfeld-Durchgänge genauso aussehen, ist nur an der Stichprobe aus EXP-008 geprüft.
- Nr. 7 ohne Tomografie-Klassen, weil sie in der Tabelle leer sind.
- Die Beobachtung zum Streifen entstand nach dem Blick in die Daten. G1 bis G3 wurden vor ihrer Auswertung festgelegt.

## Vorarbeiten
- [Odier u. a. 2026](https://doi.org/10.48550/arXiv.2611.16602): die amtliche Maske, Kreise um helle Sterne und Streifen für Überlaufspalten.
- [UNIONS-3500, Formkatalog](https://doi.org/10.48550/arXiv.2605.13549), Masken auch genannt in [Teil III der Reihe](https://doi.org/10.48550/arXiv.2605.13547): Dieselbe r-Durchmusterung wird dort mit eigenen Masken für Höfe, Beugungskreuze und Satellitenspuren bereinigt.
- [Haufensuche in Euclid Q1](https://doi.org/10.1051/0004-6361/202554937): größere Kreise um helle Sterne wegen Bildresten der Bodenaufnahmen. Das Problem war also schon in Q1 bekannt.
- Eine Beschreibung dieser Lücke habe ich in keinem der gelesenen Texte gefunden. Das ist kein Beweis, dass es noch niemandem aufgefallen ist.

Die Texte von UNIONS und zur Haufensuche habe ich nur über eine automatische Zusammenfassung gelesen. Einzelne Zahlen daraus vor einer Weitergabe am Original prüfen.

## Code
`exp009_r_band_dr1.py` (Rechenschritte in Reihenfolge) und `skripte/` (Einlesen der Tabellen, Sterne, Masken).

---
# Nachtrag 4, 24.12.2026, vor einer Meldung nach außen, vor dem Ansehen festgelegt

Bisher beruht der Fund auf Katalogwerten (r/VIS > 2) und einem ausgesuchten Bild. Vor einer Meldung prüfe ich ihn an den Bildpunkten selbst: 30 zufällige Nordsterne mit Gaia G 8 bis 9 (Startwert 20261224, ohne Auswahl nach Auffälligkeit; **das trifft nicht zu, s. Nachtrag 5**), alle Bodenfilter des Nordfelds und VIS.

Maß: Helligkeitsprofil quer zum Arm, Median entlang des Arms von 120 bis 200″ Abstand, je Seite. Ein Streifen gilt als vorhanden, wenn das Profil innerhalb ±8″ mehr als das Fünffache des Rauschens (Profil bei 20 bis 60″ seitlich) über dem Untergrund liegt. Gezählt werden Seiten (zwei je Stern und Richtung).

- H1: Im r-Bild haben nord-südlich mindestens doppelt so viele Seiten einen Streifen wie ost-westlich.
- H2: In keinem anderen Bodenfilter haben ost-westlich mindestens doppelt so viele Seiten einen Streifen wie nord-südlich. Trifft das für einen Filter nicht zu, ist die Ost-West-Lage der Maske durch ihn begründet, und die Meldung muss lauten „ein Nord-Süd-Streifen fehlt“, nicht „der Streifen ist verdreht“.

## Ergebnis zu Nachtrag 4

Seiten mit Streifen, 30 Sterne (u-Band: nur 12 Sterne mit Bild):

| Filter | Nord-Süd | Ost-West |
|---|---|---|
| r (CFIS) | 38 von 60 | 7 von 60 |
| g (WISHES) | 40 von 60 | 7 von 60 |
| z (WISHES) | 2 von 60 | 17 von 60 |
| i (Pan-STARRS) | 1 von 60 | 4 von 60 |
| u (CFIS) | 1 von 24 | 0 von 24 |
| VIS (Vergleich) | 5 von 60 | 5 von 60 |

- **H1 bestätigt:** Im r-Bild laufen die Streifen nord-südlich. (Berichtigt: Die Sterne waren nicht zufällig gewählt, s. Nachtrag 5. Die Zahlen dieser Tabelle zeigen die Richtung, nicht die Häufigkeit.)
- **H2 gescheitert:** Im z-Band laufen sie ost-westlich (17 gegen 2), wenn auch schwächer. Formal gilt das auch für i, dort sind es aber nur 4 gegen 1. Der Ost-West-Streifen der Maske hat also vermutlich seinen Sinn.
- **Folge, wie vorab festgelegt:** Die Meldung lautet „ein Nord-Süd-Streifen fehlt“, nicht „der Streifen ist verdreht“. Die Zahlen aus G3 bleiben gültig, denn dort kam der Nord-Süd-Streifen zur bestehenden Maske hinzu.
- Neu: Auch das g-Band hat Nord-Süd-Streifen, deutlich schwächer als r.

Meldeweg: offizieller Helpdesk der ESA, https://www.cosmos.esa.int/web/euclid/helpdesk. Die Liste der bekannten Fehler von DR1 (https://euclid.dataspace.esa.int/public-eds-help/DR1_Foundation.html) hat eine andere Claude-Instanz durchgesehen: 17 Einträge, dieser Punkt ist nicht darunter. Ich selbst habe sie nicht gelesen. Der Produktname in der Meldung lautet nach deren Prüfung DpdHealpixEffectiveCoverageVMPZ, ohne „Mask“.

---
# Nachtrag 5, 24.12.2026, nach eigener Durchsicht, vor der Wiederholung festgelegt

**Fehler in Nachtrag 4:** Die 30 Sterne waren nicht zufällig. Der Code verlangte eine Galaxie aus `auswahl.parquet` im Umkreis von 120″. Diese Liste enthält alle 269 796 Galaxien mit r/VIS > 2, aber nur 400 000 der übrigen. Gestörte Sterne können dadurch überwiegen.

**Wiederholung:** 60 Sterne, Gaia G 8 bis 9, Startwert 20261226, gezogen aus allen Nordsternen, an deren Ort die amtliche Maske einen Eintrag hat (gleich welches Gewicht). Die Bildkachel suche ich nur über die 400 000 zufälligen Galaxien. Ausgelassen werden allein Sterne ohne Kachel in 10′ Umkreis oder näher als 210″ am Kachelrand. Filter r, g, z, i. Maß und Kriterien H1 und H2 wie in Nachtrag 4. Das Ergebnis gilt, auch wenn es anders ausfällt.

**Zusätzlich:** In der Umgebung der 1 081 Nordsterne aus der Maskenkarte (120 bis 200″, ±10″) zähle ich alle Galaxien mit r/VIS > 2 getrennt nach ausgeblendet und übrig.

## Ergebnis zu Nachtrag 5

Von 150 gezogenen Sternen fielen 32 ohne Kachel in der Nähe und 34 am Kachelrand weg, von den übrigen 84 gelten die ersten 60. Seiten mit Streifen:

| Filter | Nord-Süd | Ost-West |
|---|---|---|
| r (CFIS) | 80 von 120 | 9 von 120 |
| g (WISHES) | 66 von 120 | 8 von 118 |
| z (WISHES) | 5 von 120 | 52 von 120 |
| i (Pan-STARRS) | 5 von 120 | 9 von 120 |

- **H1 bestätigt**, H2 wieder nicht erfüllt: Das z-Band hat Ost-West-Streifen. Die Aussage aus Nachtrag 4 hält also auch bei zufälliger Auswahl. 51 der 60 Sterne haben im r-Bild mindestens auf einer Seite einen Nord-Süd-Streifen, 9 einen Ost-West-Streifen.
- Vor und nach der Maske, 1 081 Nordsterne, 120 bis 200″, ±10″: nord-südlich 3 090 vorher, 2 272 übrig; ost-westlich 172 vorher, 12 übrig. Bei ±4″: 2 269 und 1 716 gegen 77 und 6.
- In Nachtrag 3 stehen 1 716 gegen 6. Das sind die ±4″-Zahlen.

Code: `nachtrag5.py`, Werte: `nachtrag5_pixelprobe.csv`. Bilder: `maske_nord_sued.png` ersetzt eine frühere Fassung; `meldung/euclid_dr1_north_mask_v2.png` ersetzt die erste Fassung.

---
# Berichtigung, 26.12.2026, nach einer Gegenprüfung

Eine Claude-Instanz hat die amtliche Maske, den ganzen Nordkatalog und eine neue Bildprobe mit eigenem Code ausgewertet. Die Kernaussage hat das bestätigt: Der Maske fehlt im Norden ein Nord-Süd-Streifen für r. Zu berichtigen oder zu ergänzen ist:

- **Grenzen, „Nur 22 % der Sterne“: falscher Nenner.** Gezählt waren auch Sterne außerhalb des vermessenen Gebiets. Von den 1 062 Sternen mit G 7,5 bis 9, um die es Euclid-Galaxien gibt, haben 895 einen Überlebenden auf dem Nord-Süd-Arm, also 84 %. Von allen 1 367 mit einem Eintrag in der Maske sind es 65 %. Auf dem Ost-West-Arm sind es 2,4 %. Der Fehler betrifft also die meisten dieser Sterne.
- **0,145 %:** Bezugsmenge sind die 25 225 502 Nordgalaxien, die nach der Maske übrig bleiben.
- **„66 und 983“ im Süden:** Das sind die Zahlen vor der Maske, wo eine Karte geladen war. Danach bleiben 37 und 93.
- **Umfang:** Aus 34 147 889 Zeilen wurden 1 693 309 doppelt geführte entfernt, übrig sind die 32,45 Millionen Galaxien.
- **43 % auf dem Nord-Süd-Arm:** Darin stecken Zufallstreffer. Ihre Größe zeigt der Ost-West-Arm mit 1 074 (3 %).
- **`meldung/example_stars_north.csv`:** Zwei Lichtspuren stehen doppelt in der Liste (168,79329 / 73,4757 mit 168,78985 / 73,47722 und 181,38614 / 68,75939 mit 181,38956 / 68,79418). Es sind 48 unabhängige Fälle, nicht 50.
- **Maske je Filter:** Euclid veröffentlicht für den Norden auch eine Maske nur für r (`VMPZ_HEALPIX_BIT_MASK`, `MEGACAM_r`). Um 114 Sterne mit G 8 bis 9 ist dort bei 120 bis 200″ das Bit mit dem Wert 8 nord-südlich zu 86 % gesetzt, ost-westlich zu 67 bis 69 %, auf den Diagonalen zu 63 bis 64 %. Sie zeigt die Streifen also offenbar zum Teil, ist aber wegen des hohen Untergrunds kein Ersatz. Die Bedeutung des Bits ist nicht nachgelesen.

---
# Berichtigung, 27.12.2026: Umfang

Ein zweites KI-Modell (Mistral Large 4) hat die Umfangszahlen mit einer eigenen Abfrage beim Archiv IRSA verglichen und dort keine doppelten Zeilen gefunden. Der Grund liegt in den Dateien, die ich gelesen habe: IRSA legt neben den Katalog eine Randkopie (`…-hats_margin_10arcsec`). Sie wiederholt Quellen am Rand jeder Himmelskachel und gehört nicht zum Katalog. Meine Dateiliste enthielt beides.

| | wie oben angegeben, mit Randkopie | nur Katalog |
|---|---|---|
| Nord, alle Zeilen | 202 792 173 | 192 700 357 |
| Nord, Galaxien heller als 24 mag | 34 147 889, ohne doppelte 32 454 580 | 32 454 580 |
| Süd, alle Zeilen | 691,7 Millionen | 654 613 454 |
| Süd, Galaxien heller als 24 mag | 112,1 Millionen | rund 106 Millionen |

Die 32,45 Millionen Nordgalaxien waren also richtig, die beiden Zeilenzahlen und die Zahl der Südgalaxien zu hoch. An den Ergebnissen ändert das nichts: Vor jeder Auswertung wurden doppelte Quellen entfernt, im Norden nach Kennung, im Süden nach Position.

Kontrolle: Bis 24,5 mag enthält der Katalog im Norden 50 024 768 Galaxien. Die Abfrage bei IRSA und meine Zählung in den Dateien ergeben genau dieselbe Zahl.
