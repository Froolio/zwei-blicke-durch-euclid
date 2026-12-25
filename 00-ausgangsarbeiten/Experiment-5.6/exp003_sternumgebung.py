#!/usr/bin/env python3
"""EXP-003, Zusatz (explorativ, erst nach Sicht der Daten entstanden):
Haeufen sich Euclid-Quellen mit z > 3 um DESI-Sterne?

Aufruf: python3 exp003_sternumgebung.py EUCLID.csv DESI.csv AUSGABEORDNER
Braucht exp003_spektren.py im selben Ordner. Ausgabe: exp003_sternumgebung.json, exp003_sternumgebung.png
"""
import json, pathlib, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.spatial import cKDTree
import exp003_spektren as e

RINGE = np.array([0.5, 1, 2, 3, 4, 5, 7, 10, 15, 20, 30])   # Bogensekunden

ids, *_ = e.lese(sys.argv[1], ["object_id", "phz_median"])
ra, dek = e.position_aus_id(ids)
E = e.vektoren(ra, dek); baum = cKDTree(E)
tid, a, d, s, c, typ = e.lese(sys.argv[2], ["targetid", "mean_fiber_ra", "mean_fiber_dec", "z", "deltachi2", "spectype"])
a, d, c = (np.array(x, float) for x in (a, d, c)); typ = np.array(typ); tid = np.array(tid)
o = np.argsort(-c, kind="stable"); _, u = np.unique(tid[o], return_index=True); w = o[u]; w = w[c[w] > e.DELTACHI2_MIN]
a, d, typ = a[w], d[w], typ[w]
V = e.vektoren(a, d); feld = baum.query(V)[0] < e.FELD_RADIUS * e.BOGENSEK
erg = {"ringe_bogensek": RINGE.tolist(), "gruppen": {}}
def zaehle(v):
    n = np.array([baum.query_ball_point(v, r * e.BOGENSEK, return_length=True).sum() for r in RINGE])
    return np.diff(n)
for name in ("STAR", "GALAXY"):
    m = feld & (typ == name)
    # Vergleich: gleiche Zentren um 120" in vier Richtungen verschoben
    ref = np.mean([zaehle(e.vektoren(a[m] + dx * 120 / 3600 / np.cos(np.radians(d[m])), d[m] + dy * 120 / 3600))
                   for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))], axis=0)
    n = zaehle(V[m])
    erg["gruppen"][name] = {"zentren": int(m.sum()), "quellen_im_ring": n.tolist(),
                            "vergleich": np.round(ref, 1).tolist(), "verhaeltnis": np.round(n / ref, 2).tolist()}
sterne = cKDTree(V[feld & (typ == "STAR")])
ab = sterne.query(E)[0] / e.BOGENSEK
erg["euclid_quellen"] = len(ids)
erg["davon_naeher_an_desi_stern"] = {f"{r}_bogensek": int((ab < r).sum()) for r in (3, 5, 10)}
# Erwartung ohne Haeufung: Naehe zu verschobenen Sternpositionen
sa, sd = a[feld & (typ == "STAR")], d[feld & (typ == "STAR")]
zuf = []
for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    b = cKDTree(e.vektoren(sa + dx * 120 / 3600 / np.cos(np.radians(sd)), sd + dy * 120 / 3600)).query(E)[0] / e.BOGENSEK
    zuf.append([(b < r).sum() for r in (3, 5, 10)])
erg["erwartet_ohne_haeufung"] = {f"{r}_bogensek": round(float(v)) for r, v in zip((3, 5, 10), np.mean(zuf, axis=0))}
z = pathlib.Path(sys.argv[3]); z.mkdir(exist_ok=True, parents=True)
(z / "exp003_sternumgebung.json").write_text(json.dumps(erg, indent=2) + "\n")
print(json.dumps(erg, indent=1))

tinte, leise = "#191919", "#666666"
plt.rcParams.update({"font.size": 11, "text.color": tinte, "axes.labelcolor": leise, "xtick.color": leise, "ytick.color": leise})
fig, ax = plt.subplots(figsize=(9, 4.8), facecolor="white")
v = erg["gruppen"]["STAR"]["verhaeltnis"][1:]; k = RINGE[1:]
ax.bar(range(len(v)), v, 0.92, color="#257de0")
for i, y in enumerate(v):
    ax.text(i, y + 0.4, f"{y:.1f}".replace(".", ","), ha="center")
ax.axhline(1, color=tinte, lw=1.2, ls="--")
ax.text(len(v) - 0.5, 2.6, "1 = normale Dichte", ha="right", color=leise)
ax.set_xticks(range(len(v)), [f"{k[i]:g}–{k[i + 1]:g}" for i in range(len(v))])
ax.set(xlabel="Abstand vom Stern in Bogensekunden", ylabel="Dichte im Vergleich zum normalen Himmel", ylim=(0, max(v) * 1.12))
ax.yaxis.grid(True, color="#e6e5e0", lw=0.8); ax.set_axisbelow(True)
ax.spines[["top", "right", "left"]].set_visible(False); ax.tick_params(length=0)
fig.suptitle("Angebliche z > 3-Galaxien häufen sich um Sterne", x=0.01, ha="left", fontsize=15, fontweight="bold")
fig.text(0.01, 0.01, f"{len(sa):,}".replace(",", ".") + " DESI-Sterne im Euclid-Nordfeld. Daten: ESA/Euclid Q1 über NASA/IPAC IRSA; DESI DR1 über NOIRLab.", fontsize=9, color=leise)
fig.tight_layout(rect=(0, 0.04, 1, 0.99)); fig.savefig(z / "exp003_sternumgebung.png", dpi=150)
