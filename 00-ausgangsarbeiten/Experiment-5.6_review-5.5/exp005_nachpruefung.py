#!/usr/bin/env python3
"""EXP-005: Nachpruefung von EXP-003 und Erweiterung um helle Sterne (Gaia).

Explorativ: alle Auswertungen hier entstanden nach Sicht der Daten von EXP-003.

Aufruf:  python3 exp005_nachpruefung.py EUCLID.csv DESI.csv GAIA.csv AUSGABEORDNER
EUCLID:  Datei A aus EXP-003 (object_id, phz_median, flux_vis_unif, phz_90_int1, phz_90_int2)
DESI:    Datei B aus EXP-003 (targetid, mean_fiber_ra, mean_fiber_dec, z, deltachi2, spectype)
GAIA:    ra, dec, phot_g_mean_mag; Gaia DR3 ueber IRSA (gaia_dr3_source), G < 12,
         Kreis 4 Grad um RA 269,5 / Dek 66,0
Braucht exp003_spektren.py im selben Ordner.
Ausgabe: exp005_ergebnis.json, exp005_profile.csv, exp005_klumpen.csv
Version: 1.0 (22.12.2026)
"""
import csv
import hashlib
import json
import pathlib
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from scipy.stats import binom

import exp003_spektren as e

AS = e.BOGENSEK
SPITZE = (3.60, 3.69)                       # auffaellige Haeufung von phz_median
SPITZE_BASIS = ((3.40, 3.59), (3.70, 3.89))  # Vergleichsbereiche daneben
KLUMPEN_LINK = 10.0                         # Bogensekunden, Verkettungslaenge
KLUMPEN_MIN = 5                             # Mindestgroesse eines Klumpens
DESI_STERN_R = 10.0                         # wie EXP-003 Zusatz
GAIA_KLASSEN = ((0, 9, 300), (9, 10, 180), (10, 11, 90), (11, 12, 45))  # G von, bis, Radius in "
PROFIL_RINGE = np.array([0, 5, 10, 20, 30, 45, 60, 90, 120, 180, 240, 300])
GAIA_MITTE, GAIA_RADIUS = (269.5, 66.0), 4.0
VERSCHIEBUNGEN = ((1, 0), (-1, 0), (0, 1), (0, -1))


def info(p):
    p = pathlib.Path(p)
    return {"datei": p.name, "bytes": p.stat().st_size, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}


def verschoben(ra, dek, dx, dy, bogensek):
    return e.vektoren(ra + dx * bogensek / 3600 / np.cos(np.radians(dek)), dek + dy * bogensek / 3600)


def winkel_grad(V, mitte):
    return np.degrees(np.arccos(np.clip(V @ mitte, -1, 1)))


def spitzen_ueberschuss(z):
    z = np.round(z, 2)
    n = int(((z >= SPITZE[0]) & (z <= SPITZE[1])).sum())
    b = sum(((z >= a) & (z <= c)).sum() for a, c in SPITZE_BASIS) / 40 * 10
    return {"in_spitze": n, "erwartet_ohne_spitze": round(float(b)), "ueberschuss": round(float(n - b))}


def main(euclid, desi, gaia, ziel):
    ziel = pathlib.Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    erg = {"experiment": "EXP-005", "art": "explorativ",
           "eingabe": {"euclid": info(euclid), "desi": info(desi), "gaia": info(gaia)}}

    # Euclid
    ids, zp, fl, lo, hi = e.lese(euclid, ["object_id", "phz_median", "flux_vis_unif", "phz_90_int1", "phz_90_int2"])
    _, erste = np.unique(np.array(ids), return_index=True)
    ids = [ids[i] for i in erste]
    zp, fl, lo, hi = (np.array(x, float)[erste] for x in (zp, fl, lo, hi))
    ra, dek = e.position_aus_id(ids)
    E = e.vektoren(ra, dek)
    T = cKDTree(E)
    N = len(ids)
    breite = hi - lo
    spitze = (np.round(zp, 2) >= SPITZE[0]) & (np.round(zp, 2) <= SPITZE[1])

    # DESI wie EXP-003
    tid, a, d, s, c, typ = e.lese(desi, ["targetid", "mean_fiber_ra", "mean_fiber_dec", "z", "deltachi2", "spectype"])
    a, d, s, c = (np.array(x, float) for x in (a, d, s, c))
    typ, tid = np.array([t.upper() for t in typ]), np.array(tid)
    o = np.argsort(-c, kind="stable")
    _, u = np.unique(tid[o], return_index=True)
    w = o[u]
    w = w[c[w] > e.DELTACHI2_MIN]
    a, d, s, typ = a[w], d[w], s[w], typ[w]
    V = e.vektoren(a, d)
    abst, idx = T.query(V)
    feld = abst < e.FELD_RADIUS * AS
    treffer = abst < e.RADIUS * AS
    stern = feld & (typ == "STAR")
    sa, sd = a[stern], d[stern]
    d_stern = cKDTree(V[stern]).query(E)[0] / AS
    nah_desi = d_stern < DESI_STERN_R

    # 1) Zufallstreffer analytisch (Dichte aus Klumpen-freiem Vergleich ueber verschobene DESI-Orte)
    zuf = np.mean([(T.query(verschoben(a[feld], d[feld], dx, dy, 30))[0] < e.RADIUS * AS).sum()
                   for dx, dy in VERSCHIEBUNGEN])
    tr_abst = np.sort(abst[treffer] / AS)
    erg["zufallstreffer"] = {"treffer": int(treffer.sum()), "erwartet_verschoben_30": round(float(zuf), 1),
                             "abstand_median_bogensek": round(float(np.median(tr_abst)), 2),
                             "abstand_ueber_0_25": int((tr_abst > 0.25).sum()),
                             "doppelt_getroffene_euclid_quellen": int(treffer.sum() - len(np.unique(idx[treffer])))}

    # 2) Fehlschaetzungen: Spitze, Verhaeltnis (1+z_E)/(1+z_D)
    falsch = treffer & (typ == "GALAXY") & (s < e.Z_NAH)
    zf, sf = zp[idx[falsch]], s[falsch]
    k, n, p0 = int(spitze[idx[falsch]].sum()), int(falsch.sum()), float(spitze.mean())
    verh = (1 + zf) / (1 + sf)
    erg["fehlschaetzungen"] = {
        "anzahl": n, "in_spitze": k, "erwartet_in_spitze": round(n * p0, 2),
        "p_wert_mindestens_so_viele": float(f"{binom.sf(k - 1, n, p0):.2g}"),
        "wahres_z_in_spitze": sorted(np.round(sf[spitze[idx[falsch]]], 2).tolist()),
        "verhaeltnis_1plusz": {"median": round(float(np.median(verh)), 2),
                               "min": round(float(verh.min()), 2), "max": round(float(verh.max()), 2),
                               "werte": sorted(np.round(verh, 2).tolist())},
    }

    # 3) Spitze bei z = 3,60 bis 3,69
    erg["spitze"] = {"bereich": SPITZE, **spitzen_ueberschuss(zp),
                     "intervallbreite_median_spitze": round(float(np.median(breite[spitze])), 2),
                     "intervallbreite_median_rest": round(float(np.median(breite[~spitze])), 2),
                     "mehrdeutig_spitze": round(float((lo[spitze] < 2).mean()), 3),
                     "mehrdeutig_rest": round(float((lo[~spitze] < 2).mean()), 3)}

    # 4) Sternumgebung DESI: Bestaetigung in zwei Feldhaelften
    ringe = np.array([2, 3, 4, 5, 7])
    haelften = {}
    for name, m in (("west_ra_unter_269_5", sa < 269.5), ("ost_ra_ab_269_5", sa >= 269.5)):
        def zaehl(v):
            return np.diff(np.array([T.query_ball_point(v, r * AS, return_length=True).sum() for r in ringe]))
        nn = zaehl(e.vektoren(sa[m], sd[m]))
        ref = np.mean([zaehl(verschoben(sa[m], sd[m], dx, dy, 120)) for dx, dy in VERSCHIEBUNGEN], axis=0)
        haelften[name] = {"sterne": int(m.sum()), "verhaeltnis": np.round(nn / ref, 1).tolist()}
    erg["desi_sterne_haelften"] = {"ringe_bogensek": ringe.tolist(), **haelften}

    # 5) Klumpen
    paare = T.query_pairs(KLUMPEN_LINK * AS, output_type="ndarray")
    _, lab = connected_components(coo_matrix((np.ones(len(paare)), (paare[:, 0], paare[:, 1])), shape=(N, N)),
                                  directed=False)
    groesse = np.bincount(lab)
    klumpen = groesse[lab] >= KLUMPEN_MIN
    nachbarn = T.query_ball_point(E, KLUMPEN_LINK * AS, return_length=True) - 1
    rng = np.random.default_rng(1)
    dichte = np.mean([(cKDTree(verschoben(ra, dek, dx, dy, 0)).query_ball_point(
        verschoben(ra, dek, dx, dy, 900), KLUMPEN_LINK * AS, return_length=True)).mean()
        for dx, dy in VERSCHIEBUNGEN])
    poisson2 = 1 - np.exp(-dichte) * (1 + dichte)
    hz, _ = np.histogram(zp[klumpen], [3, 3.5, 4, 4.75, 6])
    hr, _ = np.histogram(zp[~klumpen], [3, 3.5, 4, 4.75, 6])
    erg["klumpen"] = {"verkettung_bogensek": KLUMPEN_LINK, "mindestgroesse": KLUMPEN_MIN,
                      "anteil_mit_2_nachbarn": round(float((nachbarn >= 2).mean()), 4),
                      "erwartet_ohne_haeufung": round(float(poisson2), 4),
                      "klumpen": int((groesse >= KLUMPEN_MIN).sum()), "quellen_in_klumpen": int(klumpen.sum()),
                      "groesster": int(groesse.max()),
                      "z_verteilung_prozent_kanten": [3, 3.5, 4, 4.75, 6],
                      "z_verteilung_klumpen": np.round(100 * hz / hz.sum(), 1).tolist(),
                      "z_verteilung_uebrige": np.round(100 * hr / hr.sum(), 1).tolist(),
                      "mehrdeutig_klumpen": round(float((lo[klumpen] < 2).mean()), 3)}
    kl = np.where(groesse >= KLUMPEN_MIN)[0]
    mitte = np.array([E[lab == q].mean(0) for q in kl])
    mitte /= np.linalg.norm(mitte, axis=1)[:, None]
    with open(ziel / "exp005_klumpen.csv", "w") as f:
        f.write("ra,dec,quellen,phz_median_median\n")
        for q, v in sorted(zip(kl, mitte), key=lambda x: -groesse[x[0]]):
            f.write(f"{np.degrees(np.arctan2(v[1], v[0])) % 360:.5f},{np.degrees(np.arcsin(v[2])):.5f},"
                    f"{groesse[q]},{np.median(zp[lab == q]):.2f}\n")
    # Galaxienhaufen? DESI-Galaxien gleicher Rotverschiebung um Klumpenzentren gegen Zufallsorte
    g_m = feld & (typ == "GALAXY")
    TG = cKDTree(V[g_m])
    gz = s[g_m]

    def kohaerent(zentren):
        gesamt = treffer_k = 0
        for li in TG.query_ball_point(zentren, 90 * AS):
            if len(li) >= 3:
                gesamt += 1
                zz = gz[li]
                treffer_k += max((np.abs(zz - z0) < 0.01 * (1 + z0)).sum() for z0 in zz) >= 3
        return gesamt, int(treffer_k)
    zufall_orte = E[rng.choice(np.where(~klumpen)[0], len(mitte), replace=False)]
    erg["klumpen"]["haufen_test"] = {"klumpen_mit_3_desi_galaxien_90": kohaerent(mitte),
                                     "zufallsorte": kohaerent(zufall_orte),
                                     "bedeutung": "[Anzahl Orte mit >= 3 DESI-Galaxien, davon >= 3 mit gleichem z]"}

    # 6) Helle Gaia-Sterne
    g = np.genfromtxt(gaia, delimiter=",", names=True)
    GV, gm = e.vektoren(g["ra"], g["dec"]), g["phot_g_mean_mag"]
    m0 = e.vektoren(np.array([GAIA_MITTE[0]]), np.array([GAIA_MITTE[1]]))[0]
    innen_q = winkel_grad(E, m0) < GAIA_RADIUS - 0.2
    innen_g = winkel_grad(GV, m0) < GAIA_RADIUS - 0.2

    def profil(Vz):
        n = np.array([T.query_ball_point(Vz, r * AS, return_length=True).sum() if r else 0 for r in PROFIL_RINGE])
        return np.diff(n)
    profile = {}
    for g0, g1, _ in GAIA_KLASSEN:
        m = innen_g & (gm >= g0) & (gm < g1)
        nn = profil(GV[m])
        ref = np.mean([profil(verschoben(g["ra"][m], g["dec"][m], dx, dy, 600)) for dx, dy in VERSCHIEBUNGEN], axis=0)
        profile[f"G_{g0}_bis_{g1}"] = {"sterne": int(m.sum()), "quellen": nn.tolist(),
                                       "vergleich": np.round(ref, 1).tolist(),
                                       "verhaeltnis": np.round(nn / np.maximum(ref, 0.1), 2).tolist()}
    with open(ziel / "exp005_profile.csv", "w") as f:
        f.write("ring_von,ring_bis," + ",".join(profile) + "\n")
        for i in range(len(PROFIL_RINGE) - 1):
            f.write(f"{PROFIL_RINGE[i]},{PROFIL_RINGE[i + 1]},"
                    + ",".join(f"{profile[k]['verhaeltnis'][i]}" for k in profile) + "\n")

    def zone(dx=0, dy=0):
        z = np.zeros(N, bool)
        for g0, g1, r in GAIA_KLASSEN:
            m = (gm >= g0) & (gm < g1)
            Vz = verschoben(g["ra"][m], g["dec"][m], dx, dy, 600) if (dx or dy) else GV[m]
            z |= cKDTree(Vz).query(E)[0] / AS < r
        return z
    zg = zone()
    erw_g = np.mean([zone(dx, dy)[innen_q].sum() for dx, dy in VERSCHIEBUNGEN])
    erw_d = np.mean([(cKDTree(verschoben(sa, sd, dx, dy, 120)).query(E)[0] / AS < DESI_STERN_R)[innen_q].sum()
                     for dx, dy in VERSCHIEBUNGEN])
    beob_u = (zg | nah_desi)[innen_q].sum()
    erw_u = np.mean([(zone(dx, dy) | (cKDTree(verschoben(sa, sd, dx, dy, 120)).query(E)[0] / AS < DESI_STERN_R))
                     [innen_q].sum() for dx, dy in VERSCHIEBUNGEN])
    nq = int(innen_q.sum())
    kl_m = np.loadtxt(ziel / "exp005_klumpen.csv", delimiter=",", skiprows=1, ndmin=2)
    dk = cKDTree(GV).query(e.vektoren(kl_m[:, 0], kl_m[:, 1]))[0] / AS
    dz = cKDTree(GV).query(E[rng.choice(np.where(~klumpen & innen_q)[0], 20000, replace=False)])[0] / AS
    gross = kl_m[:, 2] >= 20
    erg["gaia_sterne"] = {
        "sterne_g_unter_12": int(len(gm)), "quellen_im_auswertekreis": nq,
        "profil_ringe_bogensek": PROFIL_RINGE.tolist(), "profile": profile,
        "zonen_radien": {f"G_{g0}_bis_{g1}": r for g0, g1, r in GAIA_KLASSEN},
        "zone_beobachtet": int(zg[innen_q].sum()), "zone_erwartet": round(float(erw_g)),
        "zone_ueberschuss": round(float(zg[innen_q].sum() - erw_g)),
        "desi_10_beobachtet": int(nah_desi[innen_q].sum()), "desi_10_erwartet": round(float(erw_d)),
        "vereinigt_beobachtet": int(beob_u), "vereinigt_erwartet": round(float(erw_u)),
        "vereinigt_ueberschuss": round(float(beob_u - erw_u)),
        "vereinigt_ueberschuss_anteil": round(float((beob_u - erw_u) / nq), 3),
        "klumpenquellen_in_zone": int((klumpen & zg).sum()),
        "klumpenzentren_naeher_als_180_an_stern": round(float((dk < 180).mean()), 3),
        "zufallsorte_naeher_als_180_an_stern": round(float((dz < 180).mean()), 3),
        "grosse_klumpen_20_plus": int(gross.sum()),
        "grosse_klumpen_naeher_als_180": round(float((dk[gross] < 180).mean()), 3),
        "fehlschaetzungen_in_zone": int(zg[idx[falsch]].sum()),
        "fehlschaetzungen_in_zone_erwartet_anteil": round(float(erw_g / nq), 3),
    }

    # 7) Bilanz
    rest = ~(zg | nah_desi | klumpen)
    erg["bilanz"] = {"liste": N, "gaia_zone": int(zg.sum()), "nur_desi_stern": int((nah_desi & ~zg).sum()),
                     "nur_klumpen": int((klumpen & ~zg & ~nah_desi).sum()), "unauffaellig": int(rest.sum()),
                     "spitze_alle": spitzen_ueberschuss(zp), "spitze_in_gaia_zone": spitzen_ueberschuss(zp[zg]),
                     "spitze_unauffaellig": spitzen_ueberschuss(zp[rest]),
                     "mehrdeutig_unauffaellig": round(float((lo[rest] < 2).mean()), 3),
                     "mehrdeutig_verdaechtig": round(float((lo[~rest] < 2).mean()), 3)}

    (ziel / "exp005_ergebnis.json").write_text(json.dumps(erg, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(erg, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
