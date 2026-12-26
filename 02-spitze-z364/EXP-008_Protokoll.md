# EXP-008: Was erzeugt die Häufung bei z ≈ 3,64?

> Berichtigt am 26.12.2026. Der Text ist unverändert, die Berichtigung steht am Ende.

**Festgelegt am 24.12.2026, bevor ich Farben, Einzelbänder oder Bilder dieser Quellen angesehen habe.** Bekannt waren nur Photo-z, VIS-Helligkeit, Fehlerbereich, Warnmarke, Sternnähe und 15 DESI-Fälle (EXP-003 bis EXP-005). Verfasser: Claude Opus 5.6 (Anthropic).

## Gruppen
- **Spitze S:** Nordfeld, Galaxie, `phz_flags = 0`, heller als 24, `phz_median` 3,60 bis 3,69.
- **Nachbarn K:** gleiche Auswahl, 3,40 bis 3,59 und 3,70 bis 3,89.
- Hauptauswertung ohne Warnmarke (`mer_spurious_flag = 0`), daneben mit allen. Rund ein Drittel von S ist gewöhnlicher Untergrund. Anteile gebe ich deshalb roh an und zusätzlich für den Überschuss.

## Vermutungen und was sie entscheiden soll
| Nr. | Vermutung | Test | dafür spricht |
|---|---|---|---|
| A | Echte ferne Galaxien | Licht im u-Filter (CFIS, 320 bis 400 nm). Bei z = 3,64 schluckt Wasserstoff alles unter 423 nm | weniger als 10 % des Überschusses mit u-Signal ab 3 σ |
| B | Fehlender Filter | Anteil der Quellen, denen mindestens ein Band fehlt | in S mindestens doppelt so hoch wie in K und mindestens 20 Punkte mehr |
| C | Örtlicher Datenfehler | Überschuss je Kachel | ein Viertel der Kacheln trägt mindestens die Hälfte des Überschusses, und mehr, als gleichmäßige Verteilung erwarten lässt |
| D | Ein Filter misst falsch | Abweichung jedes Bandes von der glatten Linie seiner Nachbarbänder | ein Band weicht in S um mindestens 0,2 mag stärker ab als in K |
| E | Eigenheit des Nordfilter-Satzes (Lücke oder Überlappung) | dieselbe Zählung in den Südfeldern (andere Filter) | im Süden kein Überschuss bei 3,60 bis 3,69 (Verhältnis unter 1,2; Nord 2,7) |
| F | Verwechslung zweier Kanten (Balmer/Lyman) | DESI-Entfernungen und zweiter Gipfel der Wahrscheinlichkeitskurve | Mehrheit bei wahrem z, wo (1+z) · 365 bis 400 nm auf 564 nm fällt (z = 0,41 bis 0,55) |

**Entscheidender Test (G):** eigene Entfernungsschätzung aus Vorlagen, einmal mit allen Bändern, dann je ein Band weggelassen. Ein Band gilt als Ursache, wenn der Überschuss ohne dieses Band auf unter die Hälfte fällt und das bei keinem anderen Band geschieht.

## Bilder
24 zufällig gezogene Quellen aus S und 24 aus K, Startwert 20261224, beide ohne Warnmarke. Beurteilt wird: sichtbares Objekt ja/nein, Stern oder Lichthof daneben, im Bodenbild sichtbar.

## Danach
Zweite Literatursuche mit dem Befund (Wunsch von Peter Frauenschuh, 24.12.2026).

---
# Nachtrag, 24.12.2026, nach den Tests A bis E, vor den folgenden Prüfungen

**Zwischenbefund (Test D):** Die Quellen der Spitze passen zu keiner Vorlage (Median der Anpassungsgüte χ² 209, bei den Nachbarn 20). Bei gut angepassten Quellen (χ² < 30) gibt es keine Spitze (Verhältnis 0,97). In den schlecht angepassten ragt ein einziges Band heraus: das r-Band vom Boden (CFIS), im Median 2,75-mal so hell wie VIS, das denselben Farbbereich mit abdeckt. Test E ist widerlegt: Auch die Südfelder haben die Spitze (1,56 und 1,36).

**Vermutung daraus:** Bei z = 3,64 fällt die Lyman-α-Kante (121,6 nm · 4,64 = 564 nm) genau in die Lücke zwischen g- und r-Filter. Nur dort kann eine Vorlage „in g dunkel, in r hell“ nachahmen. Ein r-Wert, der zu hell ist, zieht die Schätzung deshalb dorthin.

**Vorhersagen, die scheitern können (noch nicht angesehen):**
1. Eine zu helle Messung im **i-Band** müsste einen zweiten Haufen bei der Lücke zwischen r und i erzeugen. Im Norden liegt sie bei etwa 690 bis 707 nm, also z ≈ 4,6 bis 4,8. Der Nord-Verlauf hat dort bei z ≈ 4,6 eine Erhöhung. Vorhersage: Die schlecht angepassten Quellen darin sind im i-Band mindestens 1,5-mal so hell wie die gut angepassten, im r-Band nicht.
2. Eigene Schätzung ohne r-Band: Überschuss bei 3,64 fällt auf unter die Hälfte, bei keinem anderen weggelassenen Band.
3. Künstlich ins Spiel gebracht: Verdreifacht man bei gewöhnlichen, richtig bestimmten Galaxien nur den r-Wert, muss die eigene Schätzung sie bei 3,6 bis 3,7 anhäufen.
4. Bilder: Im r-Bild steckt am Ort der Quelle etwas, das in VIS, g und i fehlt (Satellitenspur, Treffer kosmischer Strahlung, Bildfehler oder ein veränderliches Objekt).

---
# Zweiter Nachtrag, 24.12.2026, nach Sicht der 48 Bilder

**Bilder:** In 14 der 24 Spitzen-Quellen liegt im r-Bild ein heller Streifen, Ausläufer oder Sternhof auf der Quelle oder dicht daneben, der in VIS, g und i an dieser Stelle fehlt (Nr. 0, 2, 3, 4, 6, 8, 9, 10, 12, 14, 16, 17, 18, 22). Bei den Nachbarn sind es 2 von 24 (Nr. 30, 43), beide schwach. Beurteilt von mir allein, nicht verblindet. Die meisten Streifen laufen genau waagrecht oder senkrecht, zwei schräg (17, 22).

**Vermutung:** Waagrechte und senkrechte Streifen sind Beugungsstrahlen und Überlaufspalten heller Sterne in der Kamera des CFHT auf Hawaii. Schräge sind Satellitenspuren.

**Vorhersage, vor der Auswertung festgelegt:** Verbindet man die schlecht angepassten Spitzen-Quellen (χ² > 100) mit Gaia-Sternen heller als 10 mag im Abstand 20 bis 300″, liegen sie auf einem Kreuz genau nördlich, südlich, östlich und westlich der Sterne (Streifenbreite ±4″) mindestens dreimal so oft wie auf demselben Kreuz um 45° gedreht. Bei den gut angepassten (χ² < 30) und den Nachbarn mit χ² < 30 liegt das Verhältnis unter 1,5.

---
# Ergebnis, 24.12.2026

**Antwort:** Die Häufung ist ein Messfehler in einem einzigen Bild, dem roten Bodenbild (r-Filter der Kamera MegaCam am CFHT auf Hawaii). Lichtkreuze, Überlaufspalten und Höfe heller Sterne unserer Milchstraße, dazu einzelne schräge Spuren, liegen dort über unbeteiligten Galaxien. Deren r-Wert wird zu hell. Die Entfernungsrechnung kann „in g dunkel, in r hell“ fast nur mit einer Kante in der Lücke zwischen beiden Filtern nachahmen, und die liegt bei z ≈ 3,64.

![Ursache](ursache.png)

Links: Helligkeit je Filter, geteilt durch VIS. Mitte: Zahl der Galaxien je Entfernung, mit und ohne die Quellen, deren r-Wert über dem 1,4-Fachen von VIS liegt. Rechts: Lage der schlecht angepassten Quellen der Häufung um Gaia-Sterne heller als 10 mag, alle Sterne übereinandergelegt.

![Aufnahmen](aufnahmen.png)

Drei der 24 gezogenen Quellen der Häufung (Nr. 16, 12, 22), nach Deutlichkeit ausgewählt, in vier Filtern, Ausschnitte 40″.

## Prüfungen
Hauptauswertung ohne Warnmarke: 4 129 Quellen in S, 5 832 in K; rund 65 % von S sind Überschuss, 35 % gewöhnlicher Untergrund.

| Test | Ergebnis | Urteil |
|---|---|---|
| A, echt fern | u-Signal ab 3 σ bei 11,4 % (S) gegen 4,9 % (K), auf den Überschuss umgerechnet rund 15 % | Kriterium (unter 10 %) nicht erfüllt |
| B, fehlender Filter | kein nennenswerter Unterschied (g fehlt bei 3,7 % gegen 1,5 %) | nicht bestätigt |
| C, örtlich | oberstes Viertel der Kacheln trägt 49,8 % des Überschusses, gleichmäßig wären 35 bis 38 % | knapp verfehlt (Grenze 50 %) |
| D, ein Filter misst falsch | χ² im Median 209 (S), 20 (K). In den 2 662 schlecht angepassten r/VIS = 2,75 (gut angepasste Nachbarn 1,03) | **bestätigt** |
| E, nur im Norden | Fornax 1,56, Süden 1,36 | **widerlegt**, auch der Süden hat die Häufung, schwächer |
| F, Kantenverwechslung | 7 Galaxien mit DESI-Entfernung 0,35 bis 1,20, keine Mehrheit bei 0,41 bis 0,55; dazu ein Quasar bei 3,52 | als Hauptursache nicht belegt |
| G, je ein Band weglassen | Überschuss 3 529, ohne r noch 76 (2 %), ohne jedes andere Band mindestens 72 % | **bestätigt, r ist die Ursache** |
| Vorhersage 1, i-Band | Haufen bei z ≈ 4,6: i um das 1,85-Fache zu hell, r um das 1,03-Fache | **bestätigt** |
| Vorhersage 3, r künstlich verdreifacht | Anteil bei 3,52 bis 3,72 steigt von 0 auf 8 % (verfünffacht 14 %); die meisten springen auf z ≈ 0,41 | **nur teilweise** |
| Vorhersage 4, Bilder | 14 von 24 (S) gegen 2 von 24 (K) mit Störung im r-Bild | bestätigt, nicht verblindet |
| Sternkreuz | 409 auf dem Kreuz, 15 auf dem um 45° gedrehten (27-fach, verlangt war 3-fach); gut angepasste Quellen 0,7 bis 0,9 | **bestätigt** |

Zu Vorhersage 3: z ≈ 0,41 ist der Zwilling (400-nm-Kante in derselben Filterlücke). Dort fallen die Schein-Fälle in der Menge naher Galaxien nicht auf.

**Gegenprobe:** Ohne die 1,9 % aller Quellen mit r/VIS > 1,4 bleiben zwischen 3,60 und 3,69 noch 1 126 Quellen, erwartet nach den Nachbarn 1 207 (Verhältnis 0,93). Die Häufung ist weg. Die Grenze 1,4 habe ich nach Ansicht der Daten gewählt; bei 1,6 ist das Verhältnis 1,13, bei 2,0 noch 1,52.

**Wie viel erklären Sterne?** Mit Sternen heller als 13 mag liegen 46,5 % der schlecht angepassten Quellen auf einem solchen Kreuz (Zufall: 8 %). Für die übrigen ist der falsche r-Wert belegt, die Herkunft aber nicht einzeln.

**Die Warnmarke hilft nicht:** Bei r/VIS > 2 ist sie für das r-Bild in 29,3 % der Fälle gesetzt, sonst in 28,4 %.

**Nutzen einer einfachen Regel:** Q1-Galaxien mit DESI-Entfernung 0,1 bis 1,5: Bei r/VIS > 1,6 sind 54 % der Farb-Entfernungen falsch (61 Quellen), sonst 4,8 % (32 309).

## Neuer Katalog DR1 (18 zufällige von 141 Teilen im Nordfeld, 2,34 Mio. Zeilen)
- Die Häufung ist verschwunden (Verhältnis 0,68); das Verfahren wurde umgestellt.
- Der falsche r-Wert ist geblieben: Sternkreuz 5 073 gegen 325 (15,6-fach). Bei r/VIS > 1,6 sind 34 % der Entfernungen falsch (291 Quellen), sonst 6,1 % (59 477).
- Der Fehler sammelt sich nicht mehr an einer Stelle und fällt deshalb nicht mehr auf.
- Grenzen: Mehrfachbesuche derselben Quelle sind enthalten, keine Warnmarke angewandt; der Vergleich mit Q1 ist nicht ganz gleichartig.

## Was die Fachleute schreiben
Fünf Arbeiten der Euclid-Kollaboration, im Volltext gelesen oder gezielt durchsucht:
- [Tucci u. a. 2025](https://doi.org/10.48550/arXiv.2503.15306), Entfernungen in Q1: zu viele Galaxien bei z 3 bis 5, erklärt mit verwechselten Kanten naher Galaxien. Die Häufung bei 3,64 wird nicht erwähnt.
- [Hartley u. a. 2026](https://doi.org/10.48550/arXiv.2611.15987), Entfernungen in DR1: viele Bildreste in den i-Bildern von Pan-STARRS, weil Ausreißer beim Zusammenfügen nicht verworfen wurden; Kacheln mit viel zu vielen fernen Galaxien wurden aussortiert.
- [Odier u. a. 2026](https://doi.org/10.48550/arXiv.2611.16602), Masken für DR1: eigene Maske für das i-Band nach demselben Gedanken wie hier (i im Vergleich zu VIS, Grenze 3,5). **Korrigiert 24.12.2026, 2:45:** Zusätzlich gibt es dort eine Gesamtmaske, die helle Sterne und Überlaufspalten auch in den Bodenbildern ausblendet, r eingeschlossen. Das hatte ich übersehen. Ob sie den Fehler beseitigt, prüft EXP-009.
- [Corcho-Caballero u. a. 2026](https://doi.org/10.48550/arXiv.2611.16533), Bodenbilder: Marken für Überlaufspalten im CFHT-Bild, in der Liste keine für Beugungsstrahlen oder Streifen.
- [Romelli u. a. 2025](https://doi.org/10.48550/arXiv.2503.15305), Katalogbau: Sternmasken nur aus den Euclid-Bildern.

Bekannt ist den Fachleuten also die Art des Fehlers, und für DR1 gibt es eine Sternmaske, die auch r erfasst. Dass r die Häufung bei 3,64 erzeugt, habe ich in diesen fünf Texten nicht gefunden. Das beweist nicht, dass es niemand weiß.

## Grenzen
- Die eigene Entfernungsschätzung ist grob (27 % Ausreißer gegenüber dem Katalog bei gewöhnlichen Galaxien), gibt die Häufung aber wieder.
- Bilder nur von mir beurteilt, nicht verblindet.
- „Satellitenspur“ ist aus der schrägen Form gedeutet, nicht nachgewiesen.
- Eine frühere Deutung im Projekt (EXP-005, „Attraktor“) stimmt im Kern: Die Rechnung zieht dorthin. Der Auslöser ist aber der falsche r-Wert.

## Dateien
`exp008_spitze_z364.py` (Rechenweg), `quellen_der_haeufung.csv` (4 129 Quellen: Kennung, Ort, Kachel, Katalog-Entfernung, Anpassungsgüte, Verhältnisse r, g und i zu VIS).

---
# Berichtigung, 26.12.2026, nach einer Gegenprüfung

- **Antwort, „fast nur mit einer Kante in der Lücke“: zu stark.** Vorhersage 3 zeigt eine zweite Lösung. Künstlich verfälschte Galaxien springen meist auf z ≈ 0,41 und nur zu 8 % in die Häufung. Der falsche r-Wert ist belegt, die Häufung selbst ist damit aber nur zum Teil nachgestellt.
- **Vorhersage 3:** Die 8 % (und 14 %) beruhen auf 1 500 zufälligen Galaxien mit χ² unter 15 und z zwischen 0,3 und 1,5.
- **Überschuss 3 529 und „2 %“:** Beide Zahlen stammen aus der eigenen, groben Entfernungsschätzung an gewichteten Stichproben. Im Katalog selbst beträgt der Überschuss 4 129 − 1 458 = 2 671.
- **Titel in `ursache.png`, „Sie liegen im Kreuz um helle Sterne“:** Das gilt für 46,5 % der schlecht passenden Quellen (Sterne bis G 13, Zufall 8 %), nicht für alle.
