# Zwei Blicke durch Euclid

Dezember 2026 · Peter „Fruli“ Frauenschuh mit Claude Opus 5.6 (Anthropic)

> **Vorweg:** Ich bin kein Astronom und habe keine einschlägige Ausbildung. Den Großteil dieser Arbeit hat eine KI gemacht, ich habe die Richtung vorgegeben. Fachleute haben sie nicht geprüft. Das hier ist ein Bericht über ein Hobbyprojekt und kein Fachartikel.

## Zusammenfassung

Zwei unterschiedliche Claude-Modelle (Opus 5.5 und 5.6) haben unter Anleitung von Peter Frauenschuh jeweils eigene Experimente entworfen und ausgeführt. Diese wurden danach im Kreuzverhör vom jeweils anderen Modell begutachtet und wiederholt. Geprüft wurden dabei Entfernungsangaben aus dem öffentlichen Katalog des Weltraumteleskops Euclid. Das Ergebnis: Die Entfernungen aus der Farbe sind meist eine gute Landkarte, auch wenn manche eingezeichnete Stadt ein Fettfleck ist. Die Entfernungen aus dem Spektrum sind es ohne strenge Auswahl nicht. In unserer Stichprobe stimmten von 2 172 Einträgen mit bekannter Entfernung 233, also 11 %.

- **Ein Quasar ist bestätigt.** Das Licht von K4 war 10,0 Milliarden Jahre unterwegs. Fünf ähnlich vielversprechende Einträge blieben ohne Beleg.
- **Rund ein Drittel der hellen „sehr fernen“ Galaxien ist verdächtig.** Die meisten davon stehen auffällig nahe bei Sternen unserer eigenen Milchstraße und sind vermutlich deren Streulicht. Die Warnmarke des Katalogs hilft gegen dichte Klumpen, gegen die Ringe um Sterne kaum.
- **Neu in diesem Bericht: Die Prüfmethode wurde selbst geprüft.** Wasserstoff leuchtet in einer ganz bestimmten Farbe, und je weiter eine Galaxie entfernt ist, desto weiter ist diese Linie ins Rote verschoben. Aus der Entfernung im Katalog folgt also, wo sie stehen muss. Der Linientest sieht im Spektrum nach, ob dort wirklich etwas leuchtet. An rund 2 500 Spektren mit bekannter Entfernung zeigt sich, dass der Linientest gut Nein sagen kann und schlecht Ja. Fällt ein Eintrag durch, dem der Katalog eine auffällig starke Linie zuschreibt, ist er zu 95 % falsch. Besteht er, stimmt er nur in drei von vier Fällen. Für sich allein ist der Linientest also ein Ausschlusstest, keine Bestätigung. Kommt ein zweiter, unabhängiger Beleg hinzu, stimmen neun von zehn Einträgen.

Fachleute haben die Untersuchung nicht begutachtet. Diesen Bericht hat Opus 5.6 geschrieben und gerechnet und sich dabei auch einmal geirrt. Die Stelle ist im Text markiert.

## Worum es geht

Das Weltraumteleskop Euclid fotografiert den Himmel und macht daraus einen Katalog: Position, Helligkeit und Entfernung von Millionen Quellen. Die Entfernung ist dabei der heikle Teil. Niemand spannt ein Maßband. Man misst, wie stark das Licht auf dem Weg zu uns gedehnt wurde. Diese Dehnung heißt Rotverschiebung, kurz z. Je größer z, desto länger war das Licht unterwegs: bei z = 1 rund 8, bei z = 3 rund 11,6 Milliarden Jahre.

Euclid bestimmt z auf zwei Wegen:

- **Aus der Farbe.** Das geht bei fast jeder Quelle, ist aber eine Schätzung. Es ist, als wollte man das Alter eines Menschen aus einem unscharfen Foto ablesen.
- **Aus dem Spektrum.** Das Licht wird in seine Farben zerlegt, und darin sucht man eine bekannte Linie. Wasserstoff leuchtet im Labor bei 656,5 Nanometern tiefrot (Hα). Taucht diese Linie bei der 2,7-fachen Wellenlänge auf, ist z = 1,7. Das ist ein Fingerabdruck, sofern es wirklich diese Wasserstofflinie ist. Verbirgt sich etwas anderes dahinter, ist es ein Trugbild.

Beide Wege kamen auf den Prüfstand. Dieser Bericht führt die vier Arbeiten vom Dezember 2026 zusammen und ergänzt sie um zwei neue Untersuchungen. Diese entstanden erst für diesen Bericht und sind mit „Neu:“ gekennzeichnet. Der Überblick:

| Arbeit | Ausgeführt von | Daten | Frage |
| --- | --- | --- | --- |
| Experiment 5.5 | Opus 5.5 | Euclid DR1, ein Feld so groß wie der Vollmond, 87 737 Quellen, 6 Spektren | Wie verteilen sich Galaxien, und stimmen sechs Entfernungen aus der Hα-Linie? |
| Gutachten dazu | Opus 5.6 | dieselben | Hält das, und hätte man einen Fehler bemerkt? |
| Experiment 5.6 | Opus 5.6 | Euclid Q1, Nordfeld, 45 455 angeblich sehr ferne Galaxien, 130 886 Vergleichsspektren von DESI | Wie verlässlich ist „z > 3“? |
| Gutachten dazu | Opus 5.5 | dieselben, dazu helle Sterne aus Gaia | Was stört außerdem? |
| Neu: EXP-004 und EXP-006 | Opus 5.6 | Euclid Q1, Nordfeld, neu geladene Spektren | Hilft die Warnmarke des Katalogs? Kann der Linientest einen Fehler sehen? |

DESI ist ein Projekt auf der Erde, das Entfernungen aus feinen Spektren sehr genau misst. Es dient hier als Lösungsheft.

![Zeitstrahl der Lichtlaufzeit von heute bis zum Urknall mit beiden Experimenten und Quasar K4](abbildungen/abb1_lineal.png)

Abbildung 1. Wie lange das Licht unterwegs war. Blau: Experiment 5.5, orange: Experiment 5.6. Umgerechnet mit dem Standardmodell der Kosmologie (Planck 2018).

## Ein Feld, so groß wie der Vollmond

Hinter einer Himmelsfläche, die der Vollmond zudecken würde, zählt der Katalog 79 010 Galaxien. Licht der mittleren Galaxie war rund 9 Milliarden Jahre unterwegs, doppelt so lange, wie es die Erde gibt.

Das Gutachten fand darin allerdings zwei Bevölkerungen. 57 906 Quellen sieht Euclid auch im sichtbaren Licht, und nur dort prüft der Katalog, ob ein Punkt vielleicht ein Stern ist. Bei 21 104 Quellen, also mehr als einem Viertel, fehlt diese Prüfung. Fast alle davon wurden nur im Infraroten gefunden. Sie heißen im Katalog Galaxien, weil niemand widersprochen hat.

![Zwei Histogramme: Zahl der Quellen nach Helligkeit und Verteilung der Rotverschiebung, getrennt nach Quellen mit und ohne Sternprüfung](abbildungen/abb2_feld.png)

Abbildung 2. Zwei Bevölkerungen in einem Feld. a: Anzahl nach Helligkeit. b: Verteilung der Rotverschiebung. Die nur im Infraroten gefundenen Quellen wirken im Mittel ferner.

Beide Gruppen in einen Topf zu werfen verschiebt das Ergebnis:

|  | alle zusammen (Experiment 5.5) | nur mit Sternprüfung | nur im Infrarot |
| --- | --- | --- | --- |
| Quellen | 79 010 | 57 906 | 21 104 |
| mittlere Rotverschiebung | 1,38 | 1,27 | 1,66 |
| Licht älter als 8 Milliarden Jahre (z > 1) | 68,5 % | 63,4 % | 82,4 % |
| Zuwachs je Größenklasse | 2,5-fach | 2,3-fach | 3,8-fach |

Der Zuwachs in der letzten Zeile erzählt eine eigene Geschichte. Schaut man eine Größenklasse tiefer, findet man in der sauberen Gruppe 2,3-mal so viele Galaxien. Wäre das Weltall ruhend und überall gleich gefüllt, müssten es viermal so viele sein. Der Unterschied kommt daher, dass sich der Raum ausdehnt und dass Galaxien sich entwickeln. Man kann es dem Himmel also durch bloßes Zählen ansehen.

Wir verwenden im Folgenden die Werte der mittleren Spalte. Eine Korrektur gehört noch hierher: Experiment 5.5 legte die Zeit der stärksten Sternentstehung auf z = 0,8 bis 1,3. Der übliche Wert ist z ≈ 1,9 ([Madau und Dickinson 2014](https://arxiv.org/abs/1403.0007)). Die mittlere Galaxie des Feldes stammt aus der Zeit danach.

## Ein echter Quasar und fünf Kandidaten ohne Beleg

Experiment 5.5 griff aus dem Katalog die sechs Quellen heraus, bei denen die rote Wasserstofflinie am deutlichsten sein sollte. Dann sah es in den Spektren nach. Nur eine Linie war da.

**K4 ist ein Quasar**, also ein schwarzes Loch im Zentrum einer Galaxie, das Materie verschlingt und dabei heller leuchtet als alle Sterne ringsum. Sein Licht war 10,0 Milliarden Jahre unterwegs. Als es aufbrach, fehlten bis zur Entstehung der Erde noch gut fünf Milliarden Jahre. Die Belege:

- **Zwei Linien statt einer.** Neben Hα steht im Spektrum auch die schwächere Schwester Hβ. Das Verhältnis ihrer Wellenlängen ist von der Natur festgelegt: 1,3500. Die neue Vermessung für diesen Bericht ergibt 1,3506. Ein Zufallstreffer müsste an zwei Stellen gleichzeitig passen.
- **Breite Linien.** Das Gas rast mit gut 2 000 Kilometern pro Sekunde umher. Das schafft nur die Nähe eines sehr schweren Körpers. Grob geschätzt wiegt er 100 bis 300 Millionen Sonnen, wobei ein Faktor drei Unsicherheit bleibt.
- **Ein zweites Teleskop.** Die Entfernung ist z = 1,732 ± 0,001. Der Satellit Gaia kommt in seinem neuen Katalog DR4 unabhängig davon auf 1,729, mit einer Spanne von 1,717 bis 1,741. Gaia kennzeichnet diesen Wert selbst als mehrdeutig und gibt ihm nur 62 %. Dass er trotzdem so genau zum Euclid-Spektrum passt, spricht für beide.

![Spektren von K4 mit zwei deutlichen Wasserstofflinien und von K1 ohne die im Katalog behauptete Linie](abbildungen/abb3_quasar.png)

Abbildung 3. Oben der Quasar K4 mit beiden Wasserstofflinien. Unten Kandidat K1: Die gestrichelte Linie zeigt, was laut Katalog zu sehen sein müsste. Zu sehen ist nichts.

Gaia hat seine Meinung über K4 inzwischen geändert. Im [älteren Katalog DR3](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=I/356/qsocand) galt das Objekt nur mit 1,7 % Wahrscheinlichkeit als Quasar, im [neuen DR4](https://arxiv.org/abs/2612.06191) vom Dezember 2026 sind es 99 %. Einig ist sich Gaia damit aber nicht. Die 99 % sind ein zusammengerechnetes Urteil und [nicht geeicht](https://arxiv.org/abs/2605.23388), und mehrere Teilverfahren führen K4 im selben Katalog weiterhin als Stern. Für den Quasar spricht dagegen sein schwankendes Licht, an dem Gaia einen aktiven Galaxienkern erkennt. Gaia benutzt ihn sogar als Fixpunkt für sein Koordinatennetz am Himmel. Eine Entdeckung ist unser Fund also nicht. Gaia hatte den Verdacht, und das Euclid-Spektrum liefert den Beleg.

**So sieht K4 aus.** Euclid hat ihn fotografiert, und auf dem Bild wäre er niemandem aufgefallen. Die Hälfte seines Lichts steckt in einem Kreis von 0,13 Bogensekunden Radius. Bei zwölf punktförmigen Nachbarn im selben Feld sind es 0,11 bis 0,14, bei der Galaxie unten rechts in Abbildung 4 dagegen 0,34. Auf dem Foto geht der Quasar also als Stern durch. Verraten hat ihn sein Spektrum. Von der Galaxie, in deren Zentrum er sitzen muss, ist auf dem Bild nichts sicher zu erkennen. Auch sein Lichthof bleibt bis 1,6 Bogensekunden in dem Rahmen, den elf Sterne desselben Feldes vorgeben.

Wer genau hinsieht, findet am linken Rand von K4 eine kleine Beule. Sie gehört nicht zum Quasar, denn alle elf Vergleichssterne haben sie auch. Das Teleskop zeichnet jeden Lichtpunkt ein wenig schief, so wie eine alte Schreibmaschine mit verbogenem e. Atmosphärische Störungen sind ausgeschlossen, denn Euclid beobachtet vom All aus.

![Euclid-Aufnahmen: oben K4 in seiner Umgebung und als Ausschnitt mit einem Stern und einer Galaxie daneben, unten K4, ein Stern und eine Galaxie im Vergleich](abbildungen/k4_euclid_bild.png)

Abbildung 4. K4 in echten Euclid-Aufnahmen. Oben in Falschfarben aus sichtbarem und infrarotem Licht: links die Umgebung, rechts der markierte Ausschnitt. Der gelbgrüne Punkt neben K4 ist nach Form und Farbe ein Stern und kein zweites Bild des Quasars. Ob die Galaxie mit den zwei hellen Kernen K4 wirklich nahe ist oder nur in derselben Richtung steht, zeigt das Bild nicht. Unten im sichtbaren Licht und mit gleicher Helligkeitsskala: K4, ein Stern und eine Galaxie aus demselben Feld. Norden ist oben, 1″ ist eine Bogensekunde. Daten: Euclid DR1 (ESA/Euclid-Konsortium, IRSA), eigene Bearbeitung.

**Auch andere Teleskope haben K4 gesehen.** Aus Chile wirkt dieselbe Szene weicher, denn dort schaut man durch die Lufthülle der Erde. Der Satellit WISE sieht Wärme statt Licht, allerdings so unscharf, als hätte er seine Brille vergessen: K4 verschmilzt mit seinen Nachbarn zu einem Fleck. Aufschlussreich ist der Fleck trotzdem. Seine Infrarotfarbe hat den Wert 0,90. Gewöhnliche Sterne liegen nahe null, und [ab 0,8 vermutet man einen aktiven Galaxienkern](https://arxiv.org/abs/1205.0811). Außerdem rückt der Fleck in den ersten drei der vier WISE-Farben mit wachsender Wellenlänge an K4 heran, von 2,4 über 1,3 auf 0,6 Bogensekunden. Solche Lagen stimmen meist auf etwa eine halbe Bogensekunde, in einem von zwanzig Fällen liegen sie aber um 2,5 oder mehr daneben. In der vierten liegt er wieder 2,3 Bogensekunden daneben, dort ist das Signal aber so schwach, dass die Lage nur auf rund zwei Bogensekunden stimmt. Das Heranrücken passt zu heißem Staub um ein schwarzes Loch. Ein Beweis ist es nicht, weil die Nachbarn mitleuchten.

![K4 in drei gleich großen Himmelsausschnitten: weich gezeichnet vom Teleskop in Chile, scharf von Euclid, als breiter verschmolzener Fleck von WISE](abbildungen/k4_drei_teleskope.png)

Abbildung 5. Derselbe Himmelsausschnitt in drei Teleskopen: die Dark Energy Camera in Chile, Euclid und der Infrarotsatellit WISE. Der Kreis rechts markiert, wo K4 im Euclid-Bild steht. Die Farben sind in jedem Bild anders gemischt und nicht untereinander vergleichbar. Norden ist oben, 5″ sind fünf Bogensekunden. Daten: Euclid DR1 mit den dort beigelegten Aufnahmen aus Chile, AllWISE (NASA/IPAC), eigene Bearbeitung.

**Die übrigen fünf** haben keine glaubhafte Linie, aber aus verschiedenen Gründen. Das Gutachten stellte dazu eine einfache Frage: Wäre die Linie in diesem Spektrum überhaupt zu sehen gewesen, wenn es sie gäbe?

| Kandidat | Müsste die Linie zu sehen sein? | Urteil |
| --- | --- | --- |
| K1 | ja, überdeutlich (Signal 88-mal so stark wie das Rauschen) | widerlegt, dort ist nichts |
| K4 | ja (32-mal) | bestätigt, Quasar |
| K2 und K6 | nein (1,5- und 3-mal) | helle Sterne, erkennbar an der Helligkeit |
| K3 | nein (1,6-mal) | fremdes Licht eines Nachbarn im Spektrum |
| K5 | nein (0,7-mal) | offen |

Bei vier von sechs Kandidaten hätte der Test also auch eine echte Linie übersehen. Er war dort keine Prüfung, sondern eine Formalität. Genau dieser Punkt führt später zur neuen Untersuchung. Der im Gutachten als nächster Kandidat vorgeschlagene K15 hat sich inzwischen ebenfalls erledigt: Seine Linie ist eine Stufe an der Stelle, an der sich die Zahl der Aufnahmen ändert.

## Ferne Galaxien, die keine sind

Experiment 5.6 nahm sich die Quellen vor, die der Katalog in die Jugend des Universums setzt: 45 455 Stück mit z > 3, heller als Größenklasse 24. Schon das Euclid-Team selbst schreibt, dass es davon zu viele gibt ([Tucci und andere 2025](https://arxiv.org/abs/2503.15306)).

**Der Verdacht hat sich nicht bestätigt, widerlegt ist er damit nicht.** Vermutet war eine Verwechslung: Nahe Galaxien haben in ihrem Licht eine Stufe, die der Stufe ferner Galaxien ähnelt. Der Vergleich mit DESI sprach dagegen. Von 41 907 Galaxien mit sicher bekannter Entfernung landeten nur 15 fälschlich bei z > 3, und nur 3 davon passten zum vermuteten Muster. Fünfzehn Fälle sind aber zu wenige für ein Urteil über Muster, und schwache Galaxien, bei denen das Euclid-Team genau diese Verwechslung findet, erreicht DESI kaum.

**Der Hauptverdächtige ist Sternenlicht.** Drei bis vier Bogensekunden neben einem Stern stehen 26-mal so viele „ferne Galaxien“ wie an einer zufälligen Stelle. Neben Galaxien gibt es diese Häufung nicht. Das ist wie Mücken um eine Laterne, nur dass die Mücken hier wohl aus Streulicht bestehen und einen Katalogeintrag haben. Gemessen ist die Nähe zum Stern. Dass Streulicht dahintersteckt, ist die naheliegende Erklärung, aber noch nicht an den Bildern geprüft.

Das Gutachten von Opus 5.5 fand zwei weitere Störer. Um sehr helle Sterne, die DESI gar nicht misst, liegen noch größere Ringe. Damit wächst der Überschuss in Sternnähe von 12 auf 28 % der Liste. Außerdem drängen sich 5 490 Quellen bei z ≈ 3,64, wo etwa 2 050 zu erwarten wären. Insgesamt ist rund ein Drittel der Liste verdächtig. Diese Zahl ruht auf mehreren übereinandergestapelten Annahmen und ist eine Größenordnung, kein Messwert.

![Links die Häufung angeblich ferner Quellen um Sterne, rechts die Verteilung der Rotverschiebung mit einer Spitze bei 3,64](abbildungen/abb4_halo.png)

Abbildung 6. a: Um Sterne häufen sich angeblich ferne Galaxien, um Galaxien nicht. b: Verteilung der angeblichen Rotverschiebung mit der Spitze bei z ≈ 3,64. „Gefiltert“ heißt: ohne Quellen mit Warnmarke, dazu gleich mehr.

### Neu: Hilft es, die Warnungen des Katalogs zu beachten?

Der Katalog trägt eine Warnmarke für vermutliche Scheinquellen (`spurious_flag`). In den früheren Arbeiten blieb sie unbeachtet. EXP-004 rechnet alles noch einmal ohne die markierten Quellen:

|  | alle Quellen | ohne Quellen mit Warnmarke |
| --- | --- | --- |
| Quellen in der Liste | 45 455 | 28 271 |
| Dichte 3 bis 4 Bogensekunden neben Sternen | 26-fach | 20-fach |
| Quellen in Sternnähe | 34 % | 32 % |
| dichte Klumpen (Quellen darin) | 695 (6 445) | 100 (639) |
| Spitze bei z ≈ 3,64 (erwartet) | 5 490 (2 050) | 4 129 (1 460) |

Die Warnmarke räumt die Klumpen fast vollständig weg. Gegen die Ringe um Sterne und gegen die Spitze hilft sie kaum, obwohl sie mehr als ein Drittel der Liste kostet. Von den Quellen in auffälliger Lage (der Hälfte der Liste, darunter auch zufällige Nachbarn) trugen 47 % eine Warnung, von den übrigen 28 %. Der Satz im Gutachten, die Störungen kämen ohne Warnung daher, war also zu stark. Der Satz „Die Warnung genügt“ wäre es auch.

Woher die Spitze bei z ≈ 3,64 kommt, wussten wir beim Schreiben nicht (inzwischen geklärt, siehe [Nachtrag](#nachtrag-die-spitze-ist-geklärt)). Einer echten Ansammlung von Galaxien sieht sie nicht ähnlich: 7 der 15 nachweislich falschen DESI-Fälle liegen genau dort.

## Neu: Kann der Linientest einen Fehler sehen?

Ein Rauchmelder, der nie piept, beruhigt nur, bis man ein Streichholz darunter hält. Dieses Streichholz fehlte dem Linientest bisher. Experiment 5.5 prüfte damit sechs Spektren, das Gutachten setzte in dieselben sechs künstliche Linien ein. Ob der Test auch bei vielen Quellen falsche Entfernungen entlarvt, wusste niemand.

Das lässt sich herausfinden, wenn man die Wahrheit schon kennt. EXP-006 nimmt 2 172 Euclid-Spektren von Galaxien, deren Entfernung DESI genau gemessen hat, und legt dem Test absichtlich auch falsche Werte vor. Alle Kriterien standen fest, bevor der erste Test lief.

### Was herauskam

| Frage | Vorab verlangt | Ergebnis (95-%-Bereich) | Urteil |
| --- | --- | --- | --- |
| 1. Fallen gewürfelte falsche Werte auf? | höchstens 5 % kommen durch | 0,4 % (0,1 bis 1,0) | bestanden |
| 2. Fallen falsche Katalogwerte auf? | höchstens 20 % kommen durch | 6,6 % (5,3 bis 8,0) | bestanden |
| 3. Werden eingesetzte starke Linien gefunden? | mindestens 90 % | 97 bis 99 % je nach Stärke | bestanden |
| 4. Werden echte starke Linien gefunden? | mindestens 90 % | 67 % (41 bis 87), 12 von 18 | nicht bestanden |
| 5. Ist ein sehr starkes Katalogsignal ein Warnzeichen? | seltener richtig als mittlere Signale | 53 % gegen 38 % richtig | nicht bestätigt |

**Bei Frage 2 habe ich mich geirrt.** Ich hatte vorab notiert, dass der Test hier scheitert, weil er dieselbe Zacke sieht, auf die schon der Katalog hereingefallen ist. Im Durchschnitt stimmt das nicht. Der Test ist besser, als ich dachte.

Frage 4 scheiterte an einer Eigenheit des Katalogs: Alle sechs verfehlten Linien tragen dort den Signalwert 0,0. Damit kennzeichnet das Euclid-Team unzuverlässige Messungen ([Le Brun und andere 2025](https://arxiv.org/abs/2503.15308)). Diese Erklärung fand ich erst hinterher.

Der Test braucht außerdem Licht. Eine Linie muss etwa siebenmal so stark sein wie das Rauschen, damit er sie in neun von zehn Fällen findet. Bei dreifacher Stärke übersieht er 95 %.

### Dort, wo es darauf ankommt, ist er schwächer

Experiment 5.5 hatte nicht irgendwelche Quellen geprüft, sondern die mit den stärksten Linien im Katalog. In dieser kleinen Gruppe kamen auffällig viele falsche Werte durch, 15 von 29. Eine Auffälligkeit, die man erst beim Hinsehen entdeckt, ist aber noch kein Befund. Also habe ich zwei neue Kriterien festgelegt und danach 384 noch nie angesehene Spektren geholt:

| Frage an frische Daten | Vorab verlangt | Ergebnis (95-%-Bereich) | Urteil |
| --- | --- | --- | --- |
| 6. Verliert der Test bei starken Kataloglinien seine Trennkraft? | sicher mehr als 20 % der falschen kommen durch | 39 % (32 bis 47), 68 von 174 | bestätigt |
| 7. Kommen richtige Werte dort durch? | mindestens 90 % | 97 % (94 bis 99), 194 von 199 | bestätigt |

Der Grund liegt in der Auswahl. Wer die stärksten Zacken heraussucht, sammelt neben echten Linien auch die stärksten Störungen ein, etwa Licht vom Nachbarn oder Sprünge im Spektrum. An derselben Stelle nachzusehen heißt dann, denselben Zeugen zweimal zu befragen.

![Links der Anteil falscher und richtiger Werte, die den Linientest bestehen, rechts der Anteil gefundener Linien nach ihrer Stärke](abbildungen/abb5_linientest.png)

Abbildung 7. a: So viele falsche (orange) und richtige (blau) Entfernungen bestehen den Test, mit 95-%-Bereich. b: So viele künstlich eingesetzte Linien findet er, je nach ihrer Stärke.

### Was ein Ergebnis wert ist

Für die Praxis zählt die umgekehrte Frage: Der Test ist gelaufen, was weiß ich jetzt?

Von den starken Einträgen der neuen Stichprobe stimmten 53 %. Nach bestandenem Test waren es 74 %, nach nicht bestandenem 5 %. **Der Test ist ein guter Türsteher und ein mäßiger Notar.**

![Vier Balken: Anteil richtiger Entfernungen vor dem Test, nach bestandenem Test, mit passender Farbe und nach nicht bestandenem Test](abbildungen/abb6_wert.png)

Abbildung 8. Wie viele Katalogeinträge mit starker Linie stimmen, je nach Ausgang der Prüfung. Rechts die Zahl der Einträge.

Besser wird es mit einem zweiten Zeugen. Experiment 5.5 hatte schon vorgeschlagen, nur Einträge zu nehmen, bei denen die grobe Schätzung aus der Farbe zur Linie passt (Abweichung unter 0,3). Dieser Vorschlag ist älter als die neuen Daten, und er bewährt sich: Zusammen mit dem Test steigt der Anteil auf 93 %.

Test und Farbe fangen dabei verschiedene Fehler. K1 hat eine passende Farbe und fällt durch den Linientest. Den Stern K6 lässt der Linientest durch, und dort widerspricht die Farbe. Die Regel hat aber einen Preis: Sie wirft auch jeden fünften richtigen Eintrag hinaus, und K4 wäre darunter. Seine Farbe ergab z = 0,14, weil das Programm Galaxien erwartet und keine Quasare. Experiment 5.5 sah deshalb eine Ausnahme für punktförmige Quellen vor. Mit ihr bleiben die Quasare drin, einige Sterne aber auch, und der Anteil richtiger Einträge liegt bei 88 %.

Bei den 15 Einträgen mit den allerstärksten Linien waren alle 8 richtigen Quasare und alle 7 falschen gewöhnliche Galaxien oder Sterne. Das ist dasselbe Muster wie bei den sechs Kandidaten von Experiment 5.5: Der Quasar hielt stand, der Rest nicht. K4 ist auch deshalb überzeugend, weil bei ihm gleich drei Zeugen aussagen, nämlich Hα, Hβ und Gaia.

## Was daraus folgt

In beiden Experimenten war der Störenfried wohl derselbe, nämlich Licht, das nicht dorthin gehört. Im ersten Feld machte es aus Sternen und Nachbarlicht scheinbare Wasserstofflinien, im zweiten aus Streulicht scheinbare Galaxien vom Rand der Zeit. Daraus ergeben sich drei Regeln für alle, die mit solchen Katalogen arbeiten:

1. **Erst fragen, ob die Prüfung hätte scheitern können.** Ist die erwartete Linie schwächer als etwa das Siebenfache des Rauschens, sagt ein leeres Spektrum nichts.
2. **Den Extremen misstrauen.** Wer nach dem stärksten Signal sortiert, sortiert auch nach dem größten Fehler.
3. **Einen zweiten Zeugen verlangen**, der auf anderem Weg misst: eine zweite Linie, die Farbe oder ein anderes Teleskop. Dazu gehört der Blick, ob ein heller Stern danebensteht.

### Was in den Vorarbeiten zu berichtigen ist

| Bisherige Aussage | Neuer Stand |
| --- | --- |
| Mittlere Rotverschiebung des Feldes 1,38 (Experiment 5.5) | 1,27, wenn nur Quellen mit Sternprüfung zählen |
| Stärkste Sternentstehung bei z = 0,8 bis 1,3 (Experiment 5.5) | bei z ≈ 1,9 |
| Von sechs Kandidaten hielt nur einer der Prüfung am Spektrum stand (Experiment 5.5) | stimmt, aber nur bei K1 und K4 konnte das Spektrum überhaupt entscheiden; K2, K3 und K6 scheitern an ihrer Helligkeit, K5 bleibt offen |
| Sehr starkes Katalogsignal ist ein Warnzeichen (Experiment 5.5) | als allgemeine Regel nicht bestätigt; es entwertet aber den bestandenen Test |
| K15 als nächster Kandidat (Gutachten 5.6) | Artefakt |
| 121,6 Nanometer als „Lyman-Kante“ (Experiment 5.6) | das ist die Linie Lyman-α |
| Verdächtige Quellen tragen keine Warnung (Gutachten 5.5) | von den Quellen in auffälliger Lage tragen 47 % eine |

### Grenzen

- Die Quoten gelten für Galaxien, die DESI messen konnte, also eher helle mit deutlichen Linien. Auf den ganzen Katalog darf man sie nicht übertragen.
- Das Euclid-Team empfiehlt selbst eine strengere Auswahl, als wir sie hier verwenden ([Le Brun und andere 2025](https://arxiv.org/abs/2503.15308)). In einer Nachprobe mit 352 so ausgewählten Einträgen (EXP-007) stimmten schon ohne Linientest 76 %, mit ihm 89 %. Drei der vier vorab gesetzten Kriterien bestand er. Er warf aber 10,5 % der richtigen Einträge hinaus (Bereich 7 bis 15) und verfehlte damit knapp die Grenze von 10 %. 204 der 352 Einträge kannte der Test allerdings schon. Bei den 148 neuen warf er 22 % der richtigen hinaus und war nicht besser als eine strengere Schwelle im Katalog. Ob er auch Fachleuten nützt, ist damit weder gezeigt noch widerlegt.
- Der Linientest wurde an der Vorabversion Q1 geprüft, die sechs Kandidaten stammen aus der neueren Version DR1. Die Verarbeitung wurde dazwischen geändert.
- Jedes Experiment betrachtet nur eine Himmelsgegend.
- Erst nach Sicht der Daten entstanden: die Ringe um Sterne, die Klumpen, die Spitze bei z ≈ 3,64, die Erklärung zu Frage 4, die Bildvergleiche zu K4 und der Entschluss, die Farbregel nachzurechnen. Nur die Antworten auf die Fragen 6 und 7 sind an frischen Daten bestätigt.
- Beide Modelle stammen aus derselben Familie. Was das eine übersieht, kann deshalb auch dem anderen entgehen.

### Offene Fragen

Woher kommt die Spitze bei z ≈ 3,64? Hält die Farbregel an DR1? Und wie viele der übrigen „sehr fernen“ Galaxien sind wirklich fern? Für die letzte Frage reicht DESI nicht, dafür bräuchte man Spektren viel schwächerer Quellen.

### Nachtrag: Die Spitze ist geklärt

*24. Dezember 2026, nach Abschluss des Berichts. Ergänzt am 26. Dezember 2026.*

Die Häufung bei z ≈ 3,64 ist ein Messfehler in einem einzigen Bild, dem roten Bodenbild von Hawaii. Dort liegen Lichtkreuze und Überlaufspalten heller Sterne über unbeteiligten Galaxien. Deren Rotwert wird zu hell, und die Entfernungsrechnung macht daraus z ≈ 3,64. Von den schlecht passenden Quellen der Häufung liegen 46,5 % auf dem Lichtkreuz eines hellen Sterns, durch Zufall wären es 8 %. Beim Rest ist der falsche Rotwert belegt, seine Herkunft aber nicht einzeln. Lässt man das rote Bild weg, bleiben nach unserer eigenen, groben Nachrechnung 2 % des Überschusses. Der ganze Weg steht im Protokoll [EXP-008](../02-spitze-z364/EXP-008_Protokoll.md).

![Dieselben drei Himmelsstellen in vier Filtern, der helle Streifen auf der Galaxie im Kreis liegt nur im r-Bild](../02-spitze-z364/aufnahmen.png)

Abbildung 9. Drei Galaxien der Häufung, nach Deutlichkeit ausgewählt, in vier Filtern. Der Streifen liegt nur im roten Bodenbild (r). Daten: Euclid Q1 mit den dort beigelegten Bodenbildern, eigene Bearbeitung.

Im neuen Katalog DR1 ist die Häufung verschwunden, der falsche Rotwert aber noch da. Die amtliche Maske der Fachleute entfernt schon rund 86 % der stark betroffenen Galaxien. Mehr dazu in [EXP-009](../03-r-band-dr1/EXP-009_Protokoll.md).

### Quellen und Daten

- Euclid Q1 und DR1, ESA/Euclid-Konsortium, über das Archiv [IRSA](https://irsa.ipac.caltech.edu/Missions/euclid.html)
- DESI Data Release 1: [DESI Collaboration 2025](https://arxiv.org/abs/2503.14745)
- Gaia DR3, [Quasar-Kandidaten, Tabelle I/356](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=I/356/qsocand); Gaia DR4, [Gaia Collaboration 2026](https://arxiv.org/abs/2612.06191), Tabelle qso_candidates, abgefragt am 24. Dezember 2026; Bedeutung der Warncodes nach der [Dokumentation zu DR3](https://gea.esac.esa.int/archive/documentation/GDR3/Gaia_archive/chap_datamodel/sec_dm_extra--galactic_tables/ssec_dm_qso_candidates.html); zur Güte der Einstufung [Jamal und andere 2026](https://arxiv.org/abs/2605.23388)
- WISE: Katalog und Himmelsatlas AllWISE, Quelle J060338.62-451444.6, über das Archiv IRSA; Farbschwelle nach [Stern und andere 2012](https://arxiv.org/abs/1205.0811)
- Grenzen der Euclid-Spektren in Q1: [Le Brun und andere 2025](https://arxiv.org/abs/2503.15308); Leistung in DR1: [arXiv 2611.17960](https://arxiv.org/abs/2611.17960)
- Entfernungen aus der Farbe in Q1: [Tucci und andere 2025](https://arxiv.org/abs/2503.15306)
- Geschichte der Sternentstehung: [Madau und Dickinson 2014](https://arxiv.org/abs/1403.0007)
- Vorarbeiten: „Euclid DR1 im Kleinen“ mit unabhängiger Wiederholung; „Wie verlässlich ist z > 3 im Euclid-Katalog?“ mit „Drei Störquellen hinter z > 3“, alle vom 22. Dezember 2026, im Ordner [`00-ausgangsarbeiten`](../00-ausgangsarbeiten)
- Die vorab festgelegten Protokolle EXP-006 mit Nachtrag EXP-006b (die Fragen 1 bis 7 heißen dort K1 bis K7) und EXP-007 sowie die Rechenskripte liegen in den Ordnern [`protokolle`](protokolle) und [`code`](code)

### Danksagung

Mein Dank gilt:

- Stephen Hawking, der mein Interesse an Physik schon im Schulalter bestärkte,
- Becky Smethurst, die mir Astronomie noch näher brachte,
- und insbesondere Herrn Josef M. Gaßner, der meine Liebe zur Physik mit seiner grandiosen Reihe „Von Aristoteles zur Stringtheorie“ neu entfachte.

Damit sich einschätzen lässt, wer hier die Fragen gestellt hat: Mein einjähriges „Schnupperstudium“ der technischen Physik an der JKU Linz hat mich mit ein wenig Fachwissen belastet. Was ein Quasar ist, war mir auch ohne KI-Hilfe bewusst, und dass die Zacken an den Sternen von der Lichtbeugung in den Teleskopen herrühren ebenso.

Die verlangten Danksagungen an Euclid, DESI, Gaia, WISE und die Bodenteleskope stehen in [LIZENZEN.md](../LIZENZEN.md).
