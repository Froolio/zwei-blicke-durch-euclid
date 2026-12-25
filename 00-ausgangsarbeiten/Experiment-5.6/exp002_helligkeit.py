#!/usr/bin/env python3
"""EXP-002: Haengt der Auslaeufer bei z > 3 von der Helligkeit ab?

Aufruf:  python3 exp002_helligkeit.py DATEN.csv AUSGABEORDNER
Eingabe: CSV aus dem IRSA-TAP-Dienst mit den Spalten phz_median, flux_vis_unif,
         fluxerr_vis_unif, phz_flags, phz_90_int1, phz_90_int2
Ausgabe: exp002_helligkeit.png, exp002_ergebnis.json, exp002_histogramm.csv
Version: 1.1 (22.12.2026)
  1.1: fluxerr_vis_unif ist im Q1-Archiv bei IRSA durchgehend 0. Sind alle Fehler 0,
       entfaellt der Signal/Rausch-Schnitt (steht dann im Ergebnis). Zusaetzliche
       Gegenprobe mit phz_flags = 0. Neue Kennzahl: Anteil der Galaxien mit
       z <= 3, deren Intervall ueber z = 3 reicht. Uebrige Grenzwerte unveraendert.
"""
import csv
import hashlib
import json
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

AB_NULLPUNKT = 23.9          # Fluss in Mikrojansky -> AB-Magnitude
MAG_GRENZE = 24.5            # hell: I_E < 24,5 (wie im Q1-Fachartikel, Abschnitt 5.3)
SN_MIN = 5.0                 # hell: Signal/Rauschen > 5 (ebenda)
Z_FERN = 3.0                 # "ferner Auslaeufer"
Z_MEHRDEUTIG = 2.0           # mehrdeutig: 90-%-Intervall reicht unter diesen Wert
KANTEN = np.round(np.arange(0, 6.01, 0.2), 1)
SPALTEN = ["phz_median", "flux_vis_unif", "fluxerr_vis_unif", "phz_flags",
           "phz_90_int1", "phz_90_int2"]


def zahl(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return np.nan


def lese(pfad):
    with open(pfad, newline="") as f:
        leser = csv.DictReader(f, skipinitialspace=True)
        leser.fieldnames = [x.strip().lower() for x in (leser.fieldnames or [])]
        fehlt = [s for s in SPALTEN if s not in leser.fieldnames]
        if fehlt:
            sys.exit(f"Spalten fehlen: {fehlt}. Gefunden: {leser.fieldnames[:8]}. "
                     "Ist die Datei eine Fehlermeldung des Archivs?")
        zeilen = [[zahl(z[s]) for s in SPALTEN] for z in leser]
    return np.array(zeilen, dtype=float).reshape(-1, len(SPALTEN)).T


def anteil(maske):
    """Anteil in Prozent mit statistischem Fehler (binomial, 1 Sigma)."""
    n = len(maske)
    if n == 0:
        return None
    p = float(maske.mean())
    return {"prozent": round(100 * p, 2), "fehler": round(100 * (p * (1 - p) / n) ** 0.5, 2)}


def main(quelle, ziel):
    quelle, ziel = pathlib.Path(quelle), pathlib.Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    z, fluss, fehler, flags, unten, oben = lese(quelle)

    z_ok = np.isfinite(z) & (z >= 0) & (z <= 6)
    fehler_vorhanden = bool((fehler > 0).any())
    vis_ok = (fluss > 0) & ((fehler > 0) if fehler_vorhanden else True)
    ok = z_ok & vis_ok
    mag = np.full(len(z), np.nan)
    mag[vis_ok] = AB_NULLPUNKT - 2.5 * np.log10(fluss[vis_ok])
    sn = np.divide(fluss, fehler, out=np.zeros(len(z)), where=vis_ok & (fehler > 0))
    hell = ok & (mag < MAG_GRENZE) & ((sn > SN_MIN) if fehler_vorhanden else True)
    ohne_flag = flags == 0
    gruppen = {"alle": ok, "hell": hell, "schwach": ok & ~hell,
               "hell_flag0": hell & ohne_flag, "schwach_flag0": ok & ~hell & ohne_flag}

    ergebnis = {
        "experiment": "EXP-002",
        "eingabe": {"datei": quelle.name, "bytes": quelle.stat().st_size,
                    "sha256": hashlib.sha256(quelle.read_bytes()).hexdigest()},
        "signal_rausch_schnitt": f"> {SN_MIN:g}" if fehler_vorhanden
                                 else "entfallen (alle Flussfehler sind 0)",
        "zeilen_gesamt": len(z),
        "verworfen_z_ungueltig": int((~z_ok).sum()),
        "verworfen_ohne_vis_fluss": int((z_ok & ~vis_ok).sum()),
        "phz_flags": {str(int(f)): int((flags == f).sum())
                      for f in np.unique(flags[np.isfinite(flags)])},
        "gruppen": {},
    }
    tabelle = {}
    for name, m in gruppen.items():
        n = int(m.sum())
        fern = m & (z > Z_FERN + 1e-6)
        intervall = fern & np.isfinite(unten) & np.isfinite(oben)
        tabelle[name], _ = np.histogram(np.minimum(np.round(z[m], 2) + 1e-9, 6), KANTEN)
        ergebnis["gruppen"][name] = {
            "galaxien": n,
            "median_z": round(float(np.median(z[m])), 3) if n else None,
            "median_mag": round(float(np.median(mag[m])), 2) if n else None,
            "anteil_z_groesser_3": anteil(z[m] > Z_FERN + 1e-6),
            "davon_mehrdeutig": anteil(unten[intervall] < Z_MEHRDEUTIG),
            "umgekehrt_z_bis_3_intervall_ueber_3": anteil(oben[m & ~fern] > Z_FERN + 1e-6),
        }
    (ziel / "exp002_ergebnis.json").write_text(
        json.dumps(ergebnis, indent=2, ensure_ascii=False) + "\n")
    with open(ziel / "exp002_histogramm.csv", "w") as f:
        f.write("z_von,z_bis," + ",".join(gruppen) + "\n")
        for i in range(len(KANTEN) - 1):
            f.write(f"{KANTEN[i]:.1f},{KANTEN[i + 1]:.1f},"
                    + ",".join(str(int(tabelle[g][i])) for g in gruppen) + "\n")
    print(json.dumps(ergebnis, indent=2, ensure_ascii=False))
    if not ok.any():
        sys.exit("Keine auswertbaren Galaxien.")

    tinte, leise, blau, grau = "#1f1f1e", "#6b6a66", "#2a78d6", "#e6e5e0"
    plt.rcParams.update({"font.size": 11, "text.color": tinte, "axes.labelcolor": leise,
                         "xtick.color": leise, "ytick.color": leise})
    fig, achsen = plt.subplots(1, 2, figsize=(12, 4.8), sharey=True, facecolor="white")
    for ax, name, titel in ((achsen[0], "hell", "Helle Galaxien (I_E < 24,5)"),
                            (achsen[1], "schwach", "Schwache Galaxien (Rest)")):
        g = ergebnis["gruppen"][name]
        n = max(g["galaxien"], 1)
        ax.bar(KANTEN[:-1], 100 * tabelle[name] / n, 0.2, align="edge", color=blau,
               edgecolor="white", linewidth=1.5)
        ax.axvline(Z_FERN, color=leise, lw=1, ls=":")
        if g["galaxien"]:
            a = g["anteil_z_groesser_3"]
            text = (f"{g['galaxien']:,}".replace(",", ".") + " Galaxien\n"
                    + f"Median z = {g['median_z']:.2f}\n".replace(".", ",")
                    + f"z > 3: {a['prozent']:.1f} ± {a['fehler']:.1f} %".replace(".", ","))
            if g["davon_mehrdeutig"]:
                text += f"\ndavon mehrdeutig: {g['davon_mehrdeutig']['prozent']:.0f} %"
            ax.text(0.97, 0.93, text, transform=ax.transAxes, ha="right", va="top", linespacing=1.5)
        ax.set_title(titel, loc="left", fontweight="bold")
        ax.set_xlabel("Rotverschiebung z")
        ax.set_xlim(0, 6)
        ax.yaxis.grid(True, color=grau, lw=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(length=0)
    achsen[0].set_ylabel("Anteil der Gruppe in Prozent")
    achsen[0].yaxis.set_major_formatter(lambda y, _: f"{y:g}".replace(".", ","))
    fig.suptitle("Euclid Q1: Rotverschiebung heller und schwacher Galaxien",
                 x=0.01, ha="left", fontsize=15, fontweight="bold")
    fig.text(0.01, 0.01, "Photometrische Rotverschiebungen (phz_median), Helligkeit aus flux_vis_unif. "
             "Mehrdeutig: 90-%-Intervall reicht unter z = 2. "
             "Daten: ESA/Euclid Q1 über NASA/IPAC IRSA.", fontsize=9, color=leise)
    fig.tight_layout(rect=(0, 0.04, 1, 0.98))
    fig.savefig(ziel / "exp002_helligkeit.png", dpi=150)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
