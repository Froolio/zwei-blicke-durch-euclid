# Zwei Blicke durch Euclid

**Was ein Laie und eine KI in öffentlichen Daten des Weltraumteleskops Euclid gefunden haben, und wo sie sich geirrt haben.**

> **Bitte zuerst lesen**
>
> - **Ich bin kein Astronom** und habe keine einschlägige Ausbildung.
> - **Den Großteil der Arbeit hat eine KI gemacht.** Claude (Anthropic, Modelle Opus 5.5 und Opus 5.6) hat die Versuche entworfen, gerechnet, die Bilder erstellt und die Texte geschrieben. Ich habe die Richtung vorgegeben, Fragen gestellt und nachgehakt.
> - **Keine Fachperson hat das geprüft.** Das hier ist kein Fachartikel und will keiner sein. Wer etwas davon verwenden möchte, sollte es vorher nachrechnen.
>
> Peter „Fruli“ Frauenschuh

*English summary [below](#english-summary).*

![Drei Himmelsstellen in vier Filtern: Der helle Streifen auf der Galaxie im Kreis liegt nur im roten Bodenbild](02-spitze-z364/aufnahmen.png)

*Warum manche Galaxien im Katalog viel zu weit weg sind: Im Kreis steht jeweils eine unbeteiligte Galaxie. Nur im roten Bild vom Boden (zweite Spalte) liegt fremdes Licht auf ihr.*

## Was hier liegt

| Ordner | Frage | Antwort in einem Satz |
|---|---|---|
| [`00-ausgangsarbeiten`](00-ausgangsarbeiten/README.md) | Womit fing es an? | Mit zwei Versuchen zweier KI-Modelle, die sich danach gegenseitig begutachtet haben. Einiges darin ist überholt. |
| [`01-zwei-blicke`](01-zwei-blicke/Bericht.md) | Wie sehr darf man den Entfernungen im Euclid-Katalog trauen? | Denen aus der Farbe meist, denen aus dem Spektrum nur nach strenger Auswahl: Ein Quasar ist bestätigt, und rund ein Drittel der hellen „sehr fernen“ Galaxien ist verdächtig. |
| [`02-spitze-z364`](02-spitze-z364/EXP-008_Protokoll.md) | Warum drängen sich in der Vorabversion Q1 so viele Galaxien bei Rotverschiebung 3,64? | Weil ihr Rotwert im Bodenbild falsch ist. 46,5 % der schlecht passenden Quellen liegen auf dem Lichtkreuz eines hellen Sterns (durch Zufall wären es 8 %), beim Rest ist die Herkunft nicht einzeln belegt. |
| [`03-r-band-dr1`](03-r-band-dr1/EXP-009_Protokoll.md) | Steckt dieser Fehler auch im neuen Katalog DR1? | Ja, aber die amtliche Maske der Fachleute entfernt schon rund 86 % der stark betroffenen Galaxien. Im Nordfeld fehlt ihr offenbar ein Streifen in Nord-Süd-Richtung. |

Am leichtesten liest sich der [Bericht](01-zwei-blicke/Bericht.md) (auch als [PDF](01-zwei-blicke/Bericht.pdf)). Die Protokolle sind knapper und technischer. In ihnen stehen die Prüfkriterien, wie sie vor dem jeweiligen Rechenschritt festgelegt wurden, und darunter die Ergebnisse, auch die gescheiterten Vorhersagen.

## Wie die Arbeit entstand

- **Peter Frauenschuh** gab die Richtung vor, stellte Fragen (etwa, was bei Rotverschiebung 3,64 da eigentlich strahlt) und fragte den Gaia-Katalog DR4 ab.
- **Claude Opus 5.5 und Opus 5.6** haben je einen Versuch entworfen und gerechnet und dann den Versuch des anderen begutachtet. Alles danach stammt von Opus 5.6: der Bericht und die Versuche EXP-004 und EXP-006 bis EXP-009.
- Beide Modelle kommen aus derselben Familie. Was das eine übersieht, kann auch dem anderen entgehen.
- Die Uhrzeiten in den Protokollen sind Angaben des Modells. Sie sind nicht von außen beglaubigt.
- Für diese Veröffentlichung wurden in Protokollen und Skripten nur Namen, Ablagepfade, Verweise und interne Kennungen angepasst. Die vier Ausgangsarbeiten bekamen je ein Deckblatt. Der Bericht bekam zusätzlich Vorbemerkung, Nachtrag und Danksagung.

## Berichtigungen

**26. Dezember 2026:** Zwei KI-Modelle haben das Paket noch einmal gegengeprüft, soweit sie es lesen und nachrechnen konnten. Die Kernaussage zu DR1 hat das bestätigt. Geändert wurden:

- **Bericht:** Der Verdacht auf verwechselte Kanten ist nicht bestätigt, aber auch nicht widerlegt. Die Entfernungen aus dem Spektrum stimmen ohne Auswahl nur selten. Ergänzt sind die schwächeren Ergebnisse von EXP-007 an neuen Daten und die Einschränkungen zur Ursache der Spitze bei z ≈ 3,64.
- **Protokolle EXP-006, EXP-008 und EXP-009:** Der alte Text steht unverändert da. Die Berichtigungen sind mit Datum am Ende angehängt.
- **Deckblatt** der Arbeit „Drei Störquellen“ und diese Seite: an den neuen Stand angepasst.

**27. Dezember 2026:** Im Protokoll von EXP-009 waren drei Angaben zum Umfang zu hoch, weil die Dateiliste eine Randkopie des Katalogs enthielt. Die Ergebnisse ändern sich dadurch nicht. Die richtigen Zahlen stehen am Ende des Protokolls.

## Code

Die Skripte sind Mitschriften der Rechenschritte in ihrer Reihenfolge, keine fertigen Programme. Sie laden die Daten aus den öffentlichen Archivspiegeln bei Amazon S3. Wer sie neu starten will, muss Folgendes wissen:

- Sie erwarten einen Arbeitsordner in der Umgebungsvariable `CS_WORKDIR`.
- Die Dateiliste in EXP-009 enthält neben dem Katalog auch dessen Randkopie (Ordner `…_margin_10arcsec`). Wer Zeilen zählt, muss sie weglassen.
- Einige lesen Dateien der ersten beiden Versuche aus einem Ordner `eingaben/`. Diese Dateien sind Auszüge aus den Archiven und liegen nicht bei. Die Abfragen dazu stehen in den Protokollen in [`00-ausgangsarbeiten`](00-ausgangsarbeiten).
- Ein Teil der Abbildungen nutzt eine Stilvorlage aus dem Programm Claude Science, die hier fehlt.
- Einzelne abgebrochene Rechenschritte sind im Mitschnitt ausgelassen und an der Stelle vermerkt.

Benutzt wurden Python mit numpy, pandas, scipy, matplotlib, pyarrow, astropy und astropy-healpix.

## Daten und Lizenzen

Die Originaldaten liegen nicht hier, sondern in den Archiven: [Euclid bei der ESA](https://www.cosmos.esa.int/web/euclid/dr1-data), [Euclid bei IRSA](https://irsa.ipac.caltech.edu/Missions/euclid.html), [DESI](https://data.desi.lbl.gov/doc/releases/dr1/) und [Gaia](https://www.cosmos.esa.int/web/gaia-users/archive/).

Der Code steht unter der [MIT-Lizenz](LICENSE). Für Texte, Tabellen und Bilder gilt CC BY-NC, denn sie enthalten Euclid-Daten, die nur nichtkommerziell genutzt werden dürfen. Einzelheiten und alle Quellenangaben stehen in [LIZENZEN.md](LIZENZEN.md).

## English summary

This repository documents a hobby project. **I am a layperson without training in astronomy. Almost all of the work (design, code, figures, text) was done by an AI, Claude Opus 5.5 and 5.6 by Anthropic, under my direction. No expert has reviewed it, and it is not a scientific paper.** Please treat everything here as a pointer to check, not as a result. The documents are in German.

0. **Starting points** (`00-ausgangsarbeiten`): the four original texts, partly outdated. Each has a cover page listing later corrections.
1. **Two looks through Euclid** (`01-zwei-blicke`): a check of redshifts in the public Euclid catalogues. One quasar (z = 1.732) is confirmed from two hydrogen lines. About a third of the bright sources listed at z > 3 in the Q1 northern field look suspicious, mostly because they sit close to stars. This is an order-of-magnitude estimate. Spectroscopic redshifts need strict quality cuts: without them, only 233 of 2,172 catalogue values (11 %) agreed with DESI in our sample.
2. **The pile-up at z ≈ 3.64** (`02-spitze-z364`): in Q1, the r-band flux of these galaxies in the ground-based CFIS images is too bright, which pushes the photometric redshift to about 3.64. Bleed trails, diffraction spikes and halos of bright stars are one cause: 46.5 % of the badly fitted sources lie on the cross of a bright star (8 % expected by chance). For the rest, the origin is not shown case by case. In our own coarse re-estimate, leaving out the r band removes 98 % of the excess.
3. **The same error in DR1** (`03-r-band-dr1`): the pile-up is gone, but the r-band error remains in the catalogue. The official effective coverage mask already removes about 86 % of the affected galaxies (r/VIS flux ratio above 2). In the northern field, a north-south rectangle for bleed trails in the r band appears to be missing.

## Danksagung

Wissenschaftliche Arbeit im eigentlichen Sinn habe ich hier nicht geleistet, und das will ich auch nicht behaupten. Damit sich trotzdem einschätzen lässt, wer hier die Fragen gestellt hat: Mein einjähriges „Schnupperstudium“ der technischen Physik an der JKU Linz hat mich mit ein wenig Fachwissen belastet. Was ein Quasar ist, war mir auch ohne KI-Hilfe bewusst, und dass die Zacken an den Sternen von der Lichtbeugung in den Teleskopen herrühren ebenso.

Mein Dank gilt:

- Stephen Hawking, der mein Interesse an Physik schon im Schulalter bestärkte,
- Becky Smethurst, die mir Astronomie noch näher brachte,
- und insbesondere Herrn Josef M. Gaßner, der meine Liebe zur Physik mit seiner grandiosen Reihe „Von Aristoteles zur Stringtheorie“ neu entfachte.

Danke auch an alle, die Euclid, DESI, Gaia, WISE und die Teleskope auf Hawaii und in Chile in jahrzehntelanger Arbeit entworfen und gebaut haben und ihre Daten offen zugänglich machen. Ohne diese Großzügigkeit könnte niemand vom Schreibtisch aus in den Himmel schauen.
