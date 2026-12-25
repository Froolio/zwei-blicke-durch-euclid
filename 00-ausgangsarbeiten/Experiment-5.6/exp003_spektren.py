#!/usr/bin/env python3
"""EXP-003: Wo liegen Galaxien wirklich, die Euclid bei z > 3 einordnet?

Vergleich photometrischer Rotverschiebungen (Euclid Q1, nur z > 3, Nordfeld)
mit spektroskopischen Rotverschiebungen von DESI DR1.

Aufruf:  python3 exp003_spektren.py EUCLID.csv DESI.csv AUSGABEORDNER
EUCLID:  object_id, phz_median, flux_vis_unif, phz_90_int1, phz_90_int2
DESI:    targetid, mean_fiber_ra, mean_fiber_dec, z, deltachi2, spectype
Ausgabe: exp003_spektren.png, exp003_ergebnis.json, exp003_paare.csv
Version: 1.0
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
from scipy.spatial import cKDTree

RADIUS = 0.5                 # Suchradius in Bogensekunden
VERSATZ = 30.0               # Kontrolle: Positionen um so viele Bogensekunden verschieben
FELD_RADIUS = 180.0          # im Euclid-Feld: Euclid-Quelle naeher als so viele Bogensekunden
DELTACHI2_MIN = 40.0         # strenges DESI-Kriterium fuer verlaessliche Rotverschiebung
Z_NAH, Z_FERN = 2.0, 2.5     # wahres z darunter: Fehlschaetzung / darueber: wirklich fern
KANTEN_VERH = 400.0 / 121.6  # 400-nm-Kante gegen Lyman-Kante
KANTEN_TOLERANZ = 0.10       # relative Abweichung in (1+z)
KLASSEN = np.array([0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6])
BOGENSEK = np.pi / 180 / 3600


def lese(pfad, spalten):
    with open(pfad, newline="") as f:
        leser = csv.DictReader(f, skipinitialspace=True)
        leser.fieldnames = [x.strip().lower() for x in (leser.fieldnames or [])]
        fehlt = [s for s in spalten if s not in leser.fieldnames]
        if fehlt:
            sys.exit(f"{pfad}: Spalten fehlen: {fehlt}. Gefunden: {leser.fieldnames[:8]}. "
                     "Fehlermeldung des Archivs? Dateien vertauscht?")
        zeilen = [[z[s].strip() for s in spalten] for z in leser]
    if not zeilen:
        sys.exit(f"{pfad}: keine Datenzeilen.")
    return list(zip(*zeilen))


def position_aus_id(ids):
    """object_id = Vorzeichen(Dek) + RA*1e7 + |Dek|*1e7 (neun Stellen)."""
    if any(not i.lstrip("-").isdigit() for i in ids):
        sys.exit("object_id ist keine ganze Zahl (Genauigkeit verloren?).")
    ra = np.array([int(i.lstrip("-")[:-9]) / 1e7 for i in ids])
    dek = np.array([(-1 if i[0] == "-" else 1) * int(i[-9:]) / 1e7 for i in ids])
    return ra, dek


def vektoren(ra, dek):
    a, d = np.radians(ra), np.radians(dek)
    return np.column_stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])


def info(pfad):
    p = pathlib.Path(pfad)
    return {"datei": p.name, "bytes": p.stat().st_size,
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}


def main(euclid, desi, ziel):
    ziel = pathlib.Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)

    ids, zp, fluss, lo, hi = lese(euclid, ["object_id", "phz_median", "flux_vis_unif",
                                           "phz_90_int1", "phz_90_int2"])
    n_roh = len(ids)
    _, erste = np.unique(np.array(ids), return_index=True)
    ids = [ids[i] for i in erste]
    zp, fluss, lo, hi = (np.array(x, float)[erste] for x in (zp, fluss, lo, hi))
    e_ra, e_dek = position_aus_id(ids)
    if not ((e_dek > 60) & (e_dek < 72) & (e_ra > 255) & (e_ra < 285)).all():
        sys.exit("Positionen aus object_id liegen nicht im Euclid-Nordfeld.")
    baum = cKDTree(vektoren(e_ra, e_dek))

    tid, d_ra, d_dek, zs, dchi, typ = lese(desi, ["targetid", "mean_fiber_ra", "mean_fiber_dec",
                                                  "z", "deltachi2", "spectype"])
    d_ra, d_dek, zs, dchi = (np.array(x, float) for x in (d_ra, d_dek, zs, dchi))
    typ = np.array([t.upper() for t in typ])
    # je Ziel nur das beste Spektrum
    reihe = np.argsort(-dchi, kind="stable")
    _, erst = np.unique(np.array(tid)[reihe], return_index=True)
    wahl = np.sort(reihe[erst])
    wahl = wahl[dchi[wahl] > DELTACHI2_MIN]
    d_ra, d_dek, zs, typ = d_ra[wahl], d_dek[wahl], zs[wahl], typ[wahl]

    dv = vektoren(d_ra, d_dek)
    abstand, index = baum.query(dv)
    im_feld = abstand < FELD_RADIUS * BOGENSEK
    treffer = abstand < RADIUS * BOGENSEK

    # Zufallstreffer: DESI-Positionen in vier Richtungen verschieben
    zufall = []
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        v = vektoren(d_ra + dx * VERSATZ / 3600 / np.cos(np.radians(d_dek)),
                     d_dek + dy * VERSATZ / 3600)
        zufall.append((baum.query(v)[0] < RADIUS * BOGENSEK).sum())

    gal, qso, stern = typ == "GALAXY", typ == "QSO", typ == "STAR"
    p, s = zp[index], zs
    falsch = treffer & gal & (s < Z_NAH)
    erwartet = KANTEN_VERH * (1 + s) - 1
    kante = np.abs((1 + p) / (1 + erwartet) - 1) < KANTEN_TOLERANZ
    abgedeckt = (lo[index] <= s) & (s <= hi[index])

    # Wie viele laegen zufaellig auf der Kantenlinie? Paarung mischen
    rng = np.random.default_rng(3)
    k_zufall = None
    if falsch.sum() > 1:
        pf, ef = p[falsch], erwartet[falsch]
        k_zufall = round(float(np.mean([
            (np.abs((1 + rng.permutation(pf)) / (1 + ef) - 1) < KANTEN_TOLERANZ).mean()
            for _ in range(500)])) * 100, 1)

    def proz(m, basis):
        n = int(basis.sum())
        return round(100 * float((m & basis).sum()) / n, 1) if n else None

    n_feld, _ = np.histogram(s[im_feld & gal], KLASSEN)
    n_falsch, _ = np.histogram(s[falsch], KLASSEN)
    ergebnis = {
        "experiment": "EXP-003",
        "eingabe": {"euclid": info(euclid), "desi": info(desi)},
        "euclid_zeilen": n_roh, "euclid_quellen_z_groesser_3": len(ids),
        "desi_zeilen": len(tid), "desi_verlaesslich": int(len(zs)),
        "desi_im_feld": {"galaxien": int((im_feld & gal).sum()), "quasare": int((im_feld & qso).sum()),
                         "sterne": int((im_feld & stern).sum())},
        "treffer": {"gesamt": int(treffer.sum()), "galaxien": int((treffer & gal).sum()),
                    "quasare": int((treffer & qso).sum()), "sterne": int((treffer & stern).sum())},
        "erwartete_zufallstreffer": round(float(np.mean(zufall)), 1),
        "galaxien_wahres_z_unter_2": int(falsch.sum()),
        "wirklich_fern_z_ueber_2_5": {"galaxien": int((treffer & gal & (s > Z_FERN)).sum()),
                                      "quasare": int((treffer & qso & (s > Z_FERN)).sum())},
        "fehlgeschaetzt_median_wahres_z": round(float(np.median(s[falsch])), 3) if falsch.any() else None,
        "fehlgeschaetzt_prozent_auf_kantenlinie": proz(kante, falsch),
        "kantenlinie_bei_zufaelliger_paarung_prozent": k_zufall,
        "fehlgeschaetzt_prozent_90_intervall_enthaelt_wahres_z": proz(abgedeckt, falsch),
        "rate_nach_wahrem_z": {"kanten": KLASSEN.tolist(), "desi_galaxien_im_feld": n_feld.tolist(),
                               "davon_bei_z_groesser_3_eingeordnet": n_falsch.tolist()},
    }
    (ziel / "exp003_ergebnis.json").write_text(
        json.dumps(ergebnis, indent=2, ensure_ascii=False) + "\n")
    with open(ziel / "exp003_paare.csv", "w") as f:
        f.write("object_id,z_desi,typ,phz_median,phz_90_int1,phz_90_int2,mag_vis,abstand_bogensek\n")
        for i in np.where(treffer)[0]:
            j = index[i]
            f.write(f"{ids[j]},{s[i]:.4f},{typ[i]},{zp[j]:.2f},{lo[j]:.2f},{hi[j]:.2f},"
                    f"{23.9 - 2.5 * np.log10(fluss[j]):.2f},{abstand[i] / BOGENSEK:.2f}\n")
    print(json.dumps(ergebnis, indent=2, ensure_ascii=False))

    tinte, leise, blau, orange = "#191919", "#666666", "#257de0", "#f47230"
    plt.rcParams.update({"font.size": 11, "text.color": tinte, "axes.labelcolor": leise,
                         "xtick.color": leise, "ytick.color": leise})
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 5.2), facecolor="white")
    a.plot([0, 6], [0, 6], color=leise, lw=1, ls="--")
    a.text(4.3, 3.95, "richtig", color=leise, rotation=40, ha="center", va="center")
    x = np.linspace(0, 1.2, 50)
    a.plot(x, KANTEN_VERH * (1 + x) - 1, color=tinte, lw=1.2)
    a.annotate("Verwechslung\nder Lichtkanten", (0.95, KANTEN_VERH * 1.95 - 1), xytext=(1.35, 5.55),
               va="center", arrowprops={"arrowstyle": "-", "color": leise})
    for m, farbe, form, name in ((gal, blau, "o", "Galaxien"), (qso, orange, "D", "Quasare")):
        a.scatter(s[treffer & m], p[treffer & m], s=34, color=farbe, marker=form, edgecolor="white",
                  linewidth=0.8, label=f"{name} ({int((treffer & m).sum())})", zorder=3)
    a.set(xlim=(0, 6), ylim=(2.8, 6), xlabel="Gemessen mit Spektrum (DESI)",
          ylabel="Aus Farben geschätzt (Euclid)")
    a.set_title("Geschätzte gegen gemessene Rotverschiebung", loc="left", fontweight="bold", fontsize=12)
    a.legend(frameon=False, loc="lower right")
    rate = np.divide(100.0 * n_falsch, n_feld, out=np.zeros(len(n_feld)), where=n_feld > 0)
    b.bar(KLASSEN[:-1], rate, np.diff(KLASSEN), align="edge", color=blau, edgecolor="white", linewidth=1.5)
    for k, r, nf, n in zip(KLASSEN[:-1], rate, n_falsch, n_feld):
        b.text(k + 0.1, r, f"{nf}/{n}", ha="center", va="bottom", fontsize=9, color=leise)
    b.set(xlim=(0, KLASSEN[-1]), ylim=(0, max(rate.max() * 1.15, 0.1)),
          xlabel="Gemessene Rotverschiebung (DESI)", ylabel="Prozent")
    b.set_title("Anteil, den Euclid bei z > 3 einordnet", loc="left", fontweight="bold", fontsize=12)
    for ax in (a, b):
        ax.yaxis.set_major_formatter(lambda y, _: f"{y:g}".replace(".", ","))
        ax.xaxis.set_major_formatter(lambda y, _: f"{y:g}".replace(".", ","))
        ax.yaxis.grid(True, color="#e6e5e0", lw=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(length=0)
    fig.suptitle("Euclid Q1 gegen DESI: Wie verlässlich ist „z > 3“?", x=0.01, ha="left",
                 fontsize=15, fontweight="bold")
    fig.text(0.01, 0.01, "Euclid-Nordfeld, heller als 24 mag. Daten: ESA/Euclid Q1 über NASA/IPAC IRSA; "
             "DESI DR1 über NOIRLab Astro Data Lab.", fontsize=9, color=leise)
    fig.tight_layout(rect=(0, 0.04, 1, 0.98))
    fig.savefig(ziel / "exp003_spektren.png", dpi=150)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
