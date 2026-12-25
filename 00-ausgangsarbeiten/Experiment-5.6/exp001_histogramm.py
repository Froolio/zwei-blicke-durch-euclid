#!/usr/bin/env python3
"""EXP-001: Verteilung der Euclid-Q1-Galaxien ueber die kosmische Zeit.

Aufruf:  python3 exp001_histogramm.py DATEN.csv AUSGABEORDNER
Eingabe: CSV aus dem IRSA-TAP-Dienst, Pflichtspalte phz_median.
         Optionale Spalte "anzahl": dann zaehlt jede Zeile so oft
         (so laesst sich exp001_haeufigkeiten.csv wieder einlesen).
Ausgabe: exp001_histogramm.png, exp001_ergebnis.json, exp001_haeufigkeiten.csv
Version: 1.0
"""
import csv
import hashlib
import json
import pathlib
import sys

import astropy
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from astropy.cosmology import Planck18

Z_MIN, Z_MAX = 0.0, 6.0     # Wertebereich, ausserhalb wird verworfen und gezaehlt
DZ, DT = 0.2, 0.5           # Klassenbreiten: Rotverschiebung / Milliarden Jahre


def main(quelle, ziel):
    quelle, ziel = pathlib.Path(quelle), pathlib.Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)

    with open(quelle, newline="") as f:
        leser = csv.DictReader(f, skipinitialspace=True)
        felder = [x.strip() for x in (leser.fieldnames or [])]
        if "phz_median" not in felder:
            sys.exit(f"Spalte phz_median fehlt (gefunden: {felder[:5]}). "
                     "Ist die Datei eine Fehlermeldung des Archivs?")
        leser.fieldnames = felder
        roh = [zeile["phz_median"] for zeile in leser
               for _ in range(int(zeile.get("anzahl") or 1))]

    z = np.array([float(x) if x and x.strip().lower() != "null" else np.nan for x in roh])
    ok = np.isfinite(z) & (z >= Z_MIN) & (z <= Z_MAX)
    z = z[ok]
    if not len(z):
        sys.exit("Keine gueltigen Werte in der Datei.")

    # Archivwerte liegen auf einem 0,01-Raster; Runden entfernt nur Gleitkomma-Rauschen
    max_rundung = float(np.abs(z - np.round(z, 2)).max())
    z = np.round(z, 2)
    werte, anzahlen = np.unique(z, return_counts=True)
    with open(ziel / "exp001_haeufigkeiten.csv", "w") as f:
        f.write("phz_median,anzahl\n")
        f.writelines(f"{w:.2f},{n}\n" for w, n in zip(werte, anzahlen))

    # Rueckblickzeit ueber ein feines Gitter interpolieren (schnell, Fehler < 1e-4)
    gitter = np.linspace(0, Z_MAX, 3001)
    t = np.interp(z, gitter, Planck18.lookback_time(gitter).value)

    kz = np.linspace(Z_MIN, Z_MAX, round((Z_MAX - Z_MIN) / DZ) + 1)
    kt = np.arange(0, 13.5 + DT / 2, DT)
    nz, _ = np.histogram(np.minimum(z + 1e-9, Z_MAX), kz)   # Rasterwerte auf Klassenkanten eindeutig zuordnen
    nt, _ = np.histogram(t, kt)

    ergebnis = {
        "experiment": "EXP-001",
        "eingabe": {"datei": quelle.name, "bytes": quelle.stat().st_size,
                    "sha256": hashlib.sha256(quelle.read_bytes()).hexdigest()},
        "zeilen_gesamt": len(roh),
        "verworfen": int((~ok).sum()),
        "galaxien": len(z),
        "max_rundungsabweichung": round(max_rundung, 6),
        "z_quantile_16_50_84": [round(float(q), 3) for q in np.percentile(z, [16, 50, 84])],
        "rueckblick_mrd_jahre_16_50_84": [round(float(q), 2) for q in np.percentile(t, [16, 50, 84])],
        "anteil_z_groesser_3": round(float((z > 3).mean()), 4),
        "histogramm_z": {"kanten": [round(float(k), 2) for k in kz], "anzahl": nz.tolist()},
        "histogramm_zeit": {"kanten": kt.tolist(), "anzahl": nt.tolist()},
        "kosmologie": "astropy Planck18",
        "versionen": {"python": sys.version.split()[0], "astropy": astropy.__version__,
                      "numpy": np.__version__, "matplotlib": matplotlib.__version__},
    }
    (ziel / "exp001_ergebnis.json").write_text(
        json.dumps(ergebnis, indent=2, ensure_ascii=False) + "\n")

    tinte, leise, blau = "#1f1f1e", "#6b6a66", "#2a78d6"
    plt.rcParams.update({"font.size": 11, "text.color": tinte, "axes.labelcolor": leise,
                         "xtick.color": leise, "ytick.color": leise})
    fig, achsen = plt.subplots(1, 2, figsize=(12, 4.8), facecolor="white")
    med_z, med_t = np.median(z), np.median(t)
    for ax, n, k, med, titel, xname, text in (
        (achsen[0], nz, kz, med_z, "Nach Rotverschiebung", "Rotverschiebung z",
         f"Median z = {med_z:.2f}"),
        (achsen[1], nt, kt, med_t, "Nach Rückblickzeit", "Lichtlaufzeit in Milliarden Jahren",
         f"Median {med_t:.1f} Mrd. Jahre"),
    ):
        ax.bar(k[:-1], n, np.diff(k), align="edge", color=blau, edgecolor="white", linewidth=1.5)
        ax.axvline(med, color=tinte, lw=1.2, ls="--")
        ax.set_ylim(0, n.max() * 1.18)
        rechts = med > (k[0] + k[-1]) / 2
        ax.annotate(text.replace(".", ",", 1),
                    (med, n.max() * 1.12), xytext=(-6 if rechts else 6, 0),
                    textcoords="offset points", ha="right" if rechts else "left", va="center")
        ax.set_title(titel, loc="left", fontweight="bold")
        ax.set_xlabel(xname)
        ax.set_ylabel("Galaxien pro Klasse")
        ax.set_xlim(k[0], k[-1])
        ax.yaxis.grid(True, color="#e6e5e0", lw=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(length=0)
    anzahl = f"{len(z):,}".replace(",", ".")
    fig.suptitle(f"Euclid Q1: {anzahl} Galaxien über die kosmische Zeit",
                 x=0.01, ha="left", fontsize=15, fontweight="bold")
    fig.text(0.01, 0.01, "Photometrische Rotverschiebungen (phz_median). Daten: ESA/Euclid Q1 über "
             "NASA/IPAC IRSA. Umrechnung: Planck-2018-Kosmologie.", fontsize=9, color=leise)
    fig.tight_layout(rect=(0, 0.04, 1, 0.98))
    fig.savefig(ziel / "exp001_histogramm.png", dpi=150)
    print(json.dumps({k: ergebnis[k] for k in list(ergebnis)[2:9]}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
