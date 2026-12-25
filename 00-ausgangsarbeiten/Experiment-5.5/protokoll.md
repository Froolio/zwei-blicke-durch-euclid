# Euclid DR1 – Experimentprotokoll (wiederholbar)

**Zweck:** Kurze Auswertungen echter Euclid-Daten mit möglichst wenig Download-Volumen.
**Angelegt:** 22.12.2026 · **Skript:** `euclid/euclid_analyse.py` (in diesem Projekt)
**Status:** Experiment A ist mit echten DR1-Daten ausgeführt (22.12.2026). Experiment B: Beim ersten Kandidaten ist **keine Hα-Linie nachweisbar**; der Katalogeintrag ist wahrscheinlich ein Artefakt. Als Nächstes die Kandidaten 2–6 prüfen (Link in Abschnitt 4a; siehe Logbuch).

---

## 1. Anleitung für eine neue Instanz (Kurzfassung)

1. Dieses Protokoll und `euclid/euclid_analyse.py` aus dem Projekt lesen und das Skript lokal speichern.
2. `pip install numpy matplotlib astropy astroquery` (in Claudes Arbeitsumgebung mit `--break-system-packages`).
3. Testen, ob `irsa.ipac.caltech.edu` erreichbar ist. **Diesen Host nicht ohne Freigabe umgehen.**
   - **Erreichbar → Online-Weg (Abschnitt 4b).**
   - **Nicht erreichbar → Offline-Weg (Abschnitt 4a):** Der Nutzer öffnet die Browser-Links, lädt die CSV- bzw. Spektrumdatei herunter und hängt sie an. Alternative: Den Host in Claude unter Einstellungen → Capabilities freigeben.
4. Ergebnisse (PNG + JSON) prüfen (Abschnitt 6) und im **Logbuch** (Abschnitt 8) eintragen.
5. Die festen Parameter (Abschnitt 3) nur ändern, wenn es dokumentiert wird. Sonst sind die Ergebnisse nicht mehr vergleichbar.

---

## 2. Datenquelle

| | |
|---|---|
| Release | Euclid **DR1-Foundation** (öffentlich seit 12.11.2026) |
| Archiv | NASA/IPAC **IRSA**, Spiegel des ESA-Euclid-Archivs |
| TAP-Endpunkt | `https://irsa.ipac.caltech.edu/TAP/sync` (kein Login nötig) |
| Spektren | `https://irsacloud.ipac.caltech.edu/api/spectrumdm/convert/<path>?dataset_id=euclid_combspec_dr1&hdu=<hdu>` |
| Lizenz | CC BY-NC 3.0 IGO (Namensnennung, nicht kommerziell) |
| Herkunft der Tabellen- und Spaltennamen | IRSA-Tutorials „euclid-intro-mer-catalog“ und „euclid-intro-spe-catalog“ sowie die IRSA-Seite „Euclid data access“, abgerufen am 22.12.2026 |

**Tabellen** (DR1, Wide Survey):
- `euclid_dr1_mer_catalogue_wide_survey` – Quellkatalog (Positionen, Flüsse, Flags)
- `euclid_dr1_phz_photo_z_wide` – photometrische Rotverschiebungen
- `euclid_dr1_spectro_z_spe_galaxy_candidates_wide_survey` – spektroskopische z
- `euclid_dr1_spectro_line_features_spe_line_features_wide_survey` – Emissionslinien
- `euclid.objectid_spectrafile_association_dr1` – Zuordnung object_id → Spektrumdatei

> **Achtung:** DR1- und Q1-Flüsse nicht mischen; laut IRSA sind die PSFs in DR1 anders normiert.

---

## 3. Feste Parameter

| Parameter | Wert | Bedeutung |
|---|---|---|
| Feldmitte | RA 90.7299°, Dec −45.3529° | Wide-Survey-Feld aus dem IRSA-Tutorial (Daten dort sicher vorhanden) |
| Radius | 0.25° | Fläche 0.196 deg² ≈ 1 Vollmondfläche |
| AB-Nullpunkt | 23.9 | Flüsse in µJy: m = −2.5·log₁₀(F) + 23.9 |
| Bandflüsse Y/J/H | F_det · F_X_templfit / F_vis_to_X_templfit | Rezept aus dem IRSA-Tutorial |
| Qualitätsschnitt | `flux_detection_total > 0` und `spurious_prob < 0.7` | Schwelle 0.7 empfiehlt das IRSA-Tutorial |
| Stern/Galaxie | `point_like_prob > 0.5` → Stern | einfache Trennung |
| Hα (Vakuum) | 0.65646 µm | Übergang n=3→2 im Wasserstoff; NISP misst Vakuumwellenlängen |
| Spektrum-Maske | Pixel verwerfen, wenn `MASK` ungerade oder ≥ 64 | IRSA-Regel |
| Kosmologie | Planck 2018 (astropy) | nur für die Umrechnung in Rückblickzeit |

---

## 4. Durchführung

### 4a. Offline-Weg (Nutzer lädt im Browser herunter)

**Experiment A – Katalog (gemessen: ca. 88 000 Zeilen, ca. 20 MB CSV).** Den Link im Browser öffnen und die Datei als `euclid_katalog.csv` speichern:

https://irsa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+m.object_id%2C+m.ra%2C+m.dec%2C%0A+++++++m.flux_detection_total%2C%0A+++++++m.flux_vis_to_y_templfit%2C+m.flux_vis_to_j_templfit%2C+m.flux_vis_to_h_templfit%2C%0A+++++++m.flux_y_templfit%2C+m.flux_j_templfit%2C+m.flux_h_templfit%2C%0A+++++++m.point_like_prob%2C+m.spurious_prob%2C+m.det_quality_flag%2C%0A+++++++p.phz_median%2C+p.phz_95_int_1%2C+p.phz_95_int_2%0AFROM+euclid_dr1_mer_catalogue_wide_survey+AS+m%0ALEFT+OUTER+JOIN+euclid_dr1_phz_photo_z_wide+AS+p+ON+m.object_id+%3D+p.object_id%0AWHERE+CONTAINS%28POINT%28%27ICRS%27%2C+m.ra%2C+m.dec%29%2C+CIRCLE%28%27ICRS%27%2C+90.7299%2C+-45.3529%2C+0.25%29%29+%3D+1

Danach: `python euclid_analyse.py katalog --csv euclid_katalog.csv`

**Experiment B1 – Hα-Kandidaten (20 Zeilen, wenige kB):**

https://irsa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+TOP+20+g.object_id%2C+m.ra%2C+m.dec%2C+g.spe_z%2C+g.spe_z_prob%2C%0A+++++++l.spe_line_central_wl_gf%2C+l.spe_line_flux_gf%2C+l.spe_line_snr_gf%0AFROM+euclid_dr1_spectro_z_spe_galaxy_candidates_wide_survey+AS+g%0AJOIN+euclid_dr1_spectro_line_features_spe_line_features_wide_survey+AS+l%0A+++++ON+g.object_id+%3D+l.object_id%0AJOIN+euclid_dr1_mer_catalogue_wide_survey+AS+m%0A+++++ON+g.object_id+%3D+m.object_id%0AWHERE+g.spe_rank+%3D+0+AND+l.spe_rank+%3D+0%0A++AND+l.spe_line_name+%3D+%27Halpha%27+AND+l.spe_line_snr_gf+%3E+10%0A++AND+CONTAINS%28POINT%28%27ICRS%27%2C+m.ra%2C+m.dec%29%2C+CIRCLE%28%27ICRS%27%2C+90.7299%2C+-45.3529%2C+0.25%29%29+%3D+1%0AORDER+BY+l.spe_line_snr_gf+DESC

Aus dieser Liste die erste Zeile nehmen, also die Galaxie mit der stärksten Linie. Ihre `object_id` und ihr `spe_z` im Logbuch notieren.
Hinweis: `spe_line_central_wl_gf` ist in **Ångström** angegeben, nicht in µm.

**Gewählte Galaxie (Lauf 22.12.2026):** object_id `-907493948451478476`, RA 90.74939°, Dec −45.14785°, spe_z = 1.34844, spe_z_prob = 0.986, Hα im Katalog bei 15423.6 Å, S/N = 319. Die object_ids sind negativ; das ist in DR1 normal.
B2-Link für genau diese Galaxie:
https://irsa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+objectid%2C+tileid%2C+path%2C+hdu+FROM+euclid.objectid_spectrafile_association_dr1+WHERE+objectid+%3D+-907493948451478476

**Experiment B2 – Spektrumdatei finden.** `<OBJECT_ID>` im folgenden Link ersetzen:

https://irsa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+objectid%2C+tileid%2C+path%2C+hdu+FROM+euclid.objectid_spectrafile_association_dr1+WHERE+objectid+%3D+<OBJECT_ID>

Mit `path` und `hdu` aus dem Ergebnis die Spektrum-URL bilden (siehe Abschnitt 2). Gibt es mehrere Zeilen, das Spektrum nehmen, dessen Wellenlängenbereich 0.65646·(1+spe_z) µm enthält. Das ist meist das rote Grism (1.25–1.85 µm). Die Datei herunterladen. IRSA liefert eine VOTable (`.xml`, ca. 300 kB), die Wellenlänge darin in Å.
Danach: `python euclid_analyse.py spektrum --datei <datei> --z-katalog <spe_z> --fluss-katalog <spe_line_flux_gf> --object-id <ID>`

Das Skript prüft zuerst, ob an der Katalogposition eine Linie mit S/N ≥ 5 vorhanden ist. Es gibt z nur aus, wenn der Test besteht, sonst `z_aus_halpha = null`. Mit `--fluss-katalog` zeichnet es zusätzlich das Profil ein, das die Linie laut Katalog haben müsste.

**Lehre aus dem ersten Lauf:** Ein Kandidat, dessen S/N weit über allen anderen liegt (319 gegenüber dem nächsten mit 114), ist eher ein Artefakt als ein Glücksfall. Kandidaten deshalb nicht nur nach dem höchsten S/N wählen.

**B2-Link für die Kandidaten 2–6 der B1-Liste (eine Abfrage, 5 Zeilen):**
https://irsa.ipac.caltech.edu/TAP/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=SELECT+objectid%2C+tileid%2C+path%2C+hdu+FROM+euclid.objectid_spectrafile_association_dr1+WHERE+objectid+IN+%28-907836667451353477%2C+-907591004455177362%2C+-909117041452455397%2C+-907021195455221190%2C+-909157898452592732%29

*(Eine Claude-Instanz kann die fertigen Links für B2 und die Spektrum-URL direkt erzeugen, wenn der Nutzer die object_id bzw. die Ausgabe von B2 einfügt.)*

### 4b. Online-Weg (IRSA erreichbar)
```bash
python euclid_analyse.py katalog --online --out ergebnisse
python euclid_analyse.py kandidaten --online --out ergebnisse
python euclid_analyse.py spektrum --online --object-id <ID> --z-katalog <spe_z> --out ergebnisse
```
Mit `python euclid_analyse.py links` gibt das Skript alle Abfragen und Browser-Links erneut aus.

---

## 5. Was die Experimente zeigen (Physik in Kürze)

- **A1 Photo-z-Verteilung:** Wie weit blickt Euclid zurück? Die obere Achse rechnet z in die Rückblickzeit um. Bei z = 1 ist das Licht ca. 8 Mrd. Jahre unterwegs.
- **A2 Galaxienzählung:** In einem statischen, euklidischen Universum stiege log N mit der Steigung 0.6 pro Magnitude. Die gemessene Kurve ist flacher, eine Folge von Expansion, Rotverschiebung und Galaxienentwicklung. Wo die Kurve ihr Maximum hat und danach abfällt, liegt etwa die Vollständigkeitsgrenze des Surveys.
- **A3 Farben-Helligkeits-Diagramm:** Sterne der Milchstraße liegen vor allem bei mittleren Helligkeiten. Bei Galaxien trennen sich rote, alte Systeme von blauen, sternbildenden. Rotverschiebung macht Galaxien zusätzlich röter.
- **B Hα-Spektrum:** Die Linie entsteht, wenn das Elektron im Wasserstoff von n=3 nach n=2 springt; im Labor liegt sie bei 656.46 nm. Aus der beobachteten Lage folgt z = λ_obs / 656.46 nm − 1. Nach genau diesem Prinzip baut Euclid seine 3D-Karte für die BAO-Messung.

---

## 6. Ausgaben und Plausibilitätsprüfung

| Datei | Inhalt | Plausibel, wenn … |
|---|---|---|
| `A1_photoz.png` | Histogramm phz_median | Maximum etwa bei z ≈ 0.5–1.2, Ausläufer bis z ≈ 3 und darüber |
| `A2_zaehlung.png` | dN/dm pro deg² | Anstieg bis etwa VIS ≈ 24–25.5 mag (Wide Survey), danach Abfall; Steigung zwischen 20 und 24 mag deutlich unter 0.6 |
| `A3_farben.png` | VIS−H gegen VIS | Sterne vor allem bei VIS < 24 und VIS−H ≈ 0–2; Galaxien als breite Wolke, die zu schwachen Helligkeiten dichter wird |
| `A_ergebnisse.json` | Kennzahlen | Fläche 0.1963 deg²; Galaxiendichte ≈ 4–5 × 10⁵ pro deg². Gegenprobe: DR1 meldet über 900 Mio. Galaxien auf 1975 deg² ≈ 4.6 × 10⁵ pro deg² |
| `B_spektrum.png` | Gesamtspektrum + Ausschnitt um Hα; maskierte Pixel grau | Bei echter Linie: deutlicher Peak, [N II] direkt daneben |
| `B_ergebnisse.json` | Linientest (S/N) an der Katalogposition und am stärksten Maximum; z aus Hα | Bei „Linie nachgewiesen“: Abweichung zum Katalog-spe_z kleiner als ca. 0.005. Bei „keine signifikante Linie“: Kandidat verwerfen |

---

## 7. Bekannte Unsicherheiten

- Tabellen- und Spaltennamen stammen aus den IRSA-Tutorials vom 22.12.2026. Die Abfragen A und B1 liefen damit fehlerfrei; B2 ist noch ungetestet. Schlägt eine Abfrage fehl, die Namen mit `Irsa.list_columns('<tabelle>')` prüfen.
- Der Join mit der Photo-z-Tabelle über `object_id` ist 1:1. Im Lauf vom 22.12.2026 gab es keine doppelten object_ids.
- Hellste Quellen (VIS < 19): Die Zählkurve wird dort flach, wahrscheinlich weil gesättigte Sterne nicht als punktförmig erkannt werden und bei den „Galaxien“ landen. Die Steigung deshalb erst ab 20 mag anpassen.
- Photo-z > 5 (638 Objekte im Lauf vom 22.12.2026) sind meist schwache Quellen mit unsicherer Lösung. Für Aussagen die 95-%-Intervalle (`phz_95_int_1/2`) beachten.
- Bei schwachen Quellen (VIS > 24) erfasst `point_like_prob > 0.5` auch kompakte Galaxien. Die Sterntrennung ist dort unzuverlässig.
- Der Kreis von 0.25° kann je nach Quellendichte viele Zeilen liefern. Wird die Datei zu groß oder läuft die Abfrage in ein Timeout, den Radius auf 0.15° setzen und das im Logbuch vermerken.
- Spektroskopische z im DR1 nur mit hoher `spe_z_prob` verwenden; viele Spektren zeigen keine Linien.
- Die Einheit der Wellenlänge im Spektrum erkennt das Skript automatisch (µm, nm oder Å). Die IRSA-VOTable verwendet Å.
- Kombinierte Spektren (W-COMBSPEC) haben viele maskierte Pixel und Sprünge im Kontinuum. Im ersten Spektrum wechselt das Kontinuum zwischen etwa 0.13 und 0.24 (10⁻¹⁶ erg s⁻¹ cm⁻² Å⁻¹), teils im Takt der Zahl der beitragenden Dithers (NDITH). Einzelne hohe Pixel sind deshalb keine Linien. Der Linientest rechnet diese Streuung in den Fehler ein.

---

## 8. Logbuch

| Datum | Instanz/Person | Experiment | Parameter-Änderungen | Ergebnis / Kennzahlen | Bemerkungen |
|---|---|---|---|---|---|
| 22.12.2026 | Claude | Vorbereitung | – | Skript mit synthetischen Daten getestet: alle Plots und JSON-Dateien werden erzeugt; Hα-Test z = 1.3713 (eingesetzt 1.3712) | Claudes Arbeitsumgebung erreicht IRSA/ESA nicht (Host gesperrt) → Offline-Weg nötig |
| 22.12.2026 | Nutzer + Claude | A (Katalog) | keine; Skript um Steigungsfit (20–24 mag) und Dichte pro arcmin² ergänzt | 87 737 Quellen (19,9 MB CSV); 83 624 nach Qualitätsschnitt; 79 010 Galaxien, 4 614 Sterne; ≈ 402 000 Galaxien/deg² (112/arcmin²); Photo-z-Median 1.38 (Rückblickzeit 9.2 Mrd. J.), 68.5 % bei z > 1, 28.2 % bei z > 2; Zählsteigung 0.41/mag; Maximum bei VIS ≈ 25.25 mag | Offline-Weg. Feld: RA 90.37–91.09°, Dec −45.60 bis −45.10° |
| 22.12.2026 | Nutzer + Claude | B1 (Kandidaten) | – | 20 Hα-Galaxien, S/N 42–319, z = 0.94–1.78; gewählt: object_id −907493948451478476, spe_z 1.34844; aus der Katalog-Linienlage (15423.6 Å) folgt z = 1.3495 | – |
| 22.12.2026 | Nutzer + Claude | B2 (Spektrumdatei) | – | 1 Treffer: tileid 102024534, path `euclid/dr1/SIR_COMBINED_SPECTRA/102024534/EUC_SIR_W-COMBSPEC_102024534_20250904T230255.024817Z.fits`, hdu 105. Spektrum-URL: https://irsacloud.ipac.caltech.edu/api/spectrumdm/convert/euclid/dr1/SIR_COMBINED_SPECTRA/102024534/EUC_SIR_W-COMBSPEC_102024534_20250904T230255.024817Z.fits?dataset_id=euclid_combspec_dr1&hdu=105 | Die B2-Abfrage funktioniert |
| 22.12.2026 | Nutzer + Claude | B (Spektrum, Kandidat 1) | Skript erweitert: Linientest mit S/N-Schwelle 5, Profil mit Katalogfluss, Zoom-Grafik | Spektrum: 531 Pixel, davon 296 gut (1.469–1.873 µm; blauer Teil maskiert). An der Katalogposition 1.5417 µm: Linien-S/N = 0.45; 2 von 6 Kernpixeln maskiert; das Pixel bei 1.5424 µm liegt auf Kontinuumshöhe (≈0.16). Erwartet laut Katalogfluss 7.9e-15 erg/s/cm²: Spitze ≈1.8 über dem Kontinuum, also ≈12-mal so hoch. Stärkstes Maximum im Fenster (1.5478 µm): S/N = 3.2, nicht signifikant. **Ergebnis: keine Hα-Linie nachweisbar → Katalogeintrag wahrscheinlich Artefakt; spe_z = 1.348 für dieses Objekt unbestätigt** | Nächster Schritt: Kandidaten 2–6 (B2-Link in 4a) |
| 22.12.2026 | Nutzer + Claude | B2 (Kandidaten 2–6) | – | Je 1 kombiniertes Spektrum gefunden. Spektrum-URLs (Basis `https://irsacloud.ipac.caltech.edu/api/spectrumdm/convert/`, Zusatz `?dataset_id=euclid_combspec_dr1&hdu=<hdu>`): **K2** −907836667451353477 (spe_z 1.72768, Fluss 3.90e-16): `…/102024535/EUC_SIR_W-COMBSPEC_102024535_20250904T162145.595616Z.fits`, hdu 1868 · **K3** −907591004455177362 (1.30839, 7.61e-16): `…/102024023/EUC_SIR_W-COMBSPEC_102024023_20250903T041540.511304Z.fits`, hdu 755 · **K4** −909117041452455397 (1.73204, 3.35e-15): `…/102024535/EUC_SIR_W-COMBSPEC_102024535_20250904T153506.044531Z.fits`, hdu 3654 · **K5** −907021195455221190 (1.01829, 6.17e-17): `…/102024023/EUC_SIR_W-COMBSPEC_102024023_20250903T040809.014026Z.fits`, hdu 1226 · **K6** −909157898452592732 (1.30470, 5.04e-16): `…/102024024/EUC_SIR_W-COMBSPEC_102024024_20250903T201901.696192Z.fits`, hdu 4185. „…“ steht für `euclid/dr1/SIR_COMBINED_SPECTRA` | Spektren-Auswertung steht aus |
