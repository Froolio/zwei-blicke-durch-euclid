#!/usr/bin/env python3
"""
Euclid DR1 – Mini-Analysen mit minimalem Datenvolumen
=====================================================

Experiment A  (Katalog, ca. 3–10 MB CSV):
    A1  Verteilung der photometrischen Rotverschiebungen (+ Rückblickzeit)
    A2  Galaxienzählung  dN/dm  pro Quadratgrad
    A3  Farben-Helligkeits-Diagramm (VIS − H gegen VIS), Sterne vs. Galaxien

Experiment B  (ein Spektrum, wenige kB):
    Rotverschiebung aus der H-alpha-Linie eines einzelnen NISP-Spektrums

Datenquelle: NASA/IPAC IRSA, Spiegel des ESA-Euclid-Archivs, Release DR1
(DR1-Foundation, öffentlich seit 12.11.2026). Lizenz: CC BY-NC 3.0 IGO.

Aufruf
------
  # Offline: mit Dateien, die im Browser heruntergeladen wurden
  python euclid_analyse.py katalog  --csv euclid_katalog.csv
  python euclid_analyse.py spektrum --datei spektrum.fits --z-katalog 1.234
  python euclid_analyse.py mehrlinien --datei spektrum.xml --z-katalog 1.732   # Gegentest

  # Online (wenn irsa.ipac.caltech.edu erreichbar ist): Daten selbst holen
  python euclid_analyse.py katalog  --online
  python euclid_analyse.py kandidaten --online     # H-alpha-Galaxien suchen
  python euclid_analyse.py spektrum --online --object-id <ID> --z-katalog <z>

  # Nur die Abfragen bzw. Browser-Links ausgeben
  python euclid_analyse.py links

Abhängigkeiten: numpy, matplotlib, astropy (online zusätzlich: astroquery)
  pip install numpy matplotlib astropy astroquery
"""
import argparse
import json
import sys
import urllib.parse
from pathlib import Path

import numpy as np

# ----------------------------------------------------------------------------
# Feste Parameter – bei Änderung im Protokoll dokumentieren!
# ----------------------------------------------------------------------------
RA0, DEC0, RADIUS_DEG = 90.7299, -45.3529, 0.25   # Feld im Wide Survey (aus IRSA-Tutorial)
TAP_SYNC = "https://irsa.ipac.caltech.edu/TAP/sync"
SPECTRUM_DM = "https://irsacloud.ipac.caltech.edu/api/spectrumdm/convert/"
AB_ZP_UJY = 23.9                  # AB-Nullpunkt für Flüsse in Mikrojansky
SPURIOUS_MAX = 0.7                # Quelle verwerfen, wenn spurious_prob >= 0.7
STAR_PROB_MIN = 0.5               # point_like_prob > 0.5  ->  "Stern"
HALPHA_VAC_UM = 0.65646           # H-alpha (n=3->2), Vakuum-Wellenlänge in µm

CIRCLE = f"CIRCLE('ICRS', {RA0}, {DEC0}, {RADIUS_DEG})"

ADQL_KATALOG = f"""
SELECT m.object_id, m.ra, m.dec,
       m.flux_detection_total,
       m.flux_vis_to_y_templfit, m.flux_vis_to_j_templfit, m.flux_vis_to_h_templfit,
       m.flux_y_templfit, m.flux_j_templfit, m.flux_h_templfit,
       m.point_like_prob, m.spurious_prob, m.det_quality_flag,
       p.phz_median, p.phz_95_int_1, p.phz_95_int_2
FROM euclid_dr1_mer_catalogue_wide_survey AS m
LEFT OUTER JOIN euclid_dr1_phz_photo_z_wide AS p ON m.object_id = p.object_id
WHERE CONTAINS(POINT('ICRS', m.ra, m.dec), {CIRCLE}) = 1
""".strip()

ADQL_KANDIDATEN = f"""
SELECT TOP 20 g.object_id, m.ra, m.dec, g.spe_z, g.spe_z_prob,
       l.spe_line_central_wl_gf, l.spe_line_flux_gf, l.spe_line_snr_gf
FROM euclid_dr1_spectro_z_spe_galaxy_candidates_wide_survey AS g
JOIN euclid_dr1_spectro_line_features_spe_line_features_wide_survey AS l
     ON g.object_id = l.object_id
JOIN euclid_dr1_mer_catalogue_wide_survey AS m
     ON g.object_id = m.object_id
WHERE g.spe_rank = 0 AND l.spe_rank = 0
  AND l.spe_line_name = 'Halpha' AND l.spe_line_snr_gf > 10
  AND CONTAINS(POINT('ICRS', m.ra, m.dec), {CIRCLE}) = 1
ORDER BY l.spe_line_snr_gf DESC
""".strip()


def adql_spektrumdatei(object_id):
    return ("SELECT objectid, tileid, path, hdu "
            "FROM euclid.objectid_spectrafile_association_dr1 "
            f"WHERE objectid = {int(object_id)}")


def tap_link(adql, fmt="csv"):
    """Browser-taugliche URL: liefert das Ergebnis direkt als Datei."""
    q = urllib.parse.urlencode({"REQUEST": "doQuery", "LANG": "ADQL",
                                "FORMAT": fmt, "QUERY": adql})
    return f"{TAP_SYNC}?{q}"


def spektrum_url(path, hdu):
    return (SPECTRUM_DM.rstrip("/") + "/" + str(path).lstrip("/")
            + f"?dataset_id=euclid_combspec_dr1&hdu={int(hdu)}")


# ----------------------------------------------------------------------------
# Hilfsfunktionen
# ----------------------------------------------------------------------------
def tap_query(adql):
    from astroquery.ipac.irsa import Irsa
    return Irsa.query_tap(adql, async_job=True).to_table()


def col(t, name):
    """Spalte als float-Array; maskierte/leere Werte -> NaN."""
    c = t[name]
    if hasattr(c, "filled"):
        c = c.filled(np.nan)
    return np.asarray(c, dtype=float)


def ab_mag(flux_ujy):
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(flux_ujy > 0, -2.5 * np.log10(flux_ujy) + AB_ZP_UJY, np.nan)


def kreisflaeche_deg2(radius_deg):
    # exakte Kalotte, in Quadratgrad
    return 2 * np.pi * (1 - np.cos(np.radians(radius_deg))) * (180 / np.pi) ** 2


# ----------------------------------------------------------------------------
# Experiment A
# ----------------------------------------------------------------------------
def experiment_katalog(t, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from astropy.cosmology import Planck18

    out.mkdir(parents=True, exist_ok=True)
    n_roh = len(t)
    f_det = col(t, "flux_detection_total")
    spur = col(t, "spurious_prob")
    ok = (f_det > 0) & ~(spur >= SPURIOUS_MAX)

    vis = ab_mag(f_det)
    def band(x):  # Fluss im Band x, auf Gesamtfluss skaliert (IRSA-Rezept)
        with np.errstate(divide="ignore", invalid="ignore"):
            return f_det * col(t, f"flux_{x}_templfit") / col(t, f"flux_vis_to_{x}_templfit")
    h = ab_mag(band("h"))
    star = col(t, "point_like_prob") > STAR_PROB_MIN
    gal = ok & ~star
    zph = col(t, "phz_median")

    flaeche = kreisflaeche_deg2(RADIUS_DEG)
    res = {"n_quellen_roh": int(n_roh), "n_nach_qualitaetsschnitt": int(ok.sum()),
           "n_galaxien": int(gal.sum()), "n_sterne": int((ok & star).sum()),
           "flaeche_deg2": round(float(flaeche), 4)}

    # A1 – Photo-z
    zg = zph[gal & np.isfinite(zph) & (zph >= 0)]
    if zg.size:
        res.update({"photoz_n": int(zg.size), "photoz_median": round(float(np.median(zg)), 3),
                    "photoz_anteil_z_gt_1": round(float((zg > 1).mean()), 3),
                    "photoz_anteil_z_gt_2": round(float((zg > 2).mean()), 3),
                    "rueckblickzeit_bei_median_Gyr":
                        round(float(Planck18.lookback_time(np.median(zg)).value), 2)})
        fig, ax = plt.subplots(figsize=(7, 4.5))
        ax.hist(zg, bins=np.arange(0, 6.01, 0.1), color="#3a6ea5")
        ax.set_xlabel("photometrische Rotverschiebung z (phz_median)")
        ax.set_ylabel("Anzahl Galaxien")
        ax2 = ax.secondary_xaxis("top")
        ticks = [0.5, 1, 2, 3, 5]
        ax2.set_xticks(ticks)
        ax2.set_xticklabels([f"{Planck18.lookback_time(z).value:.1f}" for z in ticks])
        ax2.set_xlabel("Rückblickzeit [Mrd. Jahre] (Planck 2018)")
        ax.set_title(f"Euclid DR1 – {zg.size} Galaxien, {flaeche:.3f} deg²", fontsize=10)
        fig.tight_layout(); fig.savefig(out / "A1_photoz.png", dpi=150); plt.close(fig)

    # A2 – Zählstatistik
    m = vis[gal & np.isfinite(vis)]
    bins = np.arange(16, 30.01, 0.5)
    n, e = np.histogram(m, bins)
    mitte = 0.5 * (e[1:] + e[:-1])
    dichte = n / flaeche / 0.5            # pro deg² pro mag
    res["galaxien_pro_deg2"] = int(round(gal.sum() / flaeche))
    res["galaxien_pro_arcmin2"] = round(float(gal.sum() / flaeche / 3600), 1)
    fit = (mitte >= 20) & (mitte <= 24) & (n > 0)
    if fit.sum() >= 3:   # Steigung d log10 N / dm im vollständigen Bereich
        res["zaehlung_steigung_20_24mag"] = round(float(np.polyfit(mitte[fit], np.log10(dichte[fit]), 1)[0]), 3)
    if n.any():
        res["zaehlung_maximum_bei_VIS_mag"] = float(mitte[np.argmax(n)])
        fig, ax = plt.subplots(figsize=(7, 4.5))
        sel = n > 0
        ax.errorbar(mitte[sel], dichte[sel], yerr=np.sqrt(n[sel]) / flaeche / 0.5,
                    fmt="o", ms=4, color="#3a6ea5", label="Euclid-Galaxien")
        # Referenzsteigung 0.6 (euklidisch, statisch) – nur zur Orientierung
        ref_m = 20.0; ref = np.interp(ref_m, mitte[sel], dichte[sel])
        xx = np.array([17, 24])
        ax.plot(xx, ref * 10 ** (0.6 * (xx - ref_m)), "--", color="grey",
                label="Steigung 0,6 (euklidischer Raum)")
        ax.set_yscale("log"); ax.set_xlabel("VIS-Helligkeit [AB mag]")
        ax.set_ylabel("N pro deg² pro mag"); ax.legend()
        ax.set_title("Galaxienzählung – Maximum ≈ Vollständigkeitsgrenze", fontsize=10)
        fig.tight_layout(); fig.savefig(out / "A2_zaehlung.png", dpi=150); plt.close(fig)

    # A3 – Farben-Helligkeits-Diagramm
    f = ok & np.isfinite(vis) & np.isfinite(h)
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.scatter(vis[f & ~star], (vis - h)[f & ~star], s=1, alpha=0.25, c="#3a6ea5", label="Galaxien")
    ax.scatter(vis[f & star], (vis - h)[f & star], s=2, alpha=0.6, c="#d1495b", label="Sterne (punktförmig)")
    ax.set_xlim(16, 28); ax.set_ylim(-1.5, 4)
    ax.set_xlabel("VIS [AB mag]"); ax.set_ylabel("VIS − H [mag]  (größer = röter)")
    ax.legend(markerscale=6); ax.set_title("Farben-Helligkeits-Diagramm", fontsize=10)
    fig.tight_layout(); fig.savefig(out / "A3_farben.png", dpi=150); plt.close(fig)

    (out / "A_ergebnisse.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return res


# ----------------------------------------------------------------------------
# Experiment B
# ----------------------------------------------------------------------------
def lese_spektrum(quelle, alles=False):
    """Liest ein Euclid-Spektrum (FITS oder VOTable). Wellenlänge immer in µm.
    alles=False: nur gute Pixel (wl, sig). alles=True: dict mit allen Spalten + Maske."""
    import warnings
    from astropy.table import Table
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")          # VOUnit-Warnungen zu 'Angstrom'/'erg'
        t = Table.read(quelle)
    names = {c.upper(): c for c in t.colnames}
    wl = np.asarray(t[names["WAVELENGTH"]], dtype=float)
    sig = np.asarray(t[names["SIGNAL"]], dtype=float)
    mask = np.asarray(t[names["MASK"]], dtype=int) if "MASK" in names else np.zeros(wl.size, int)
    err = np.asarray(t[names["UNCERTAINTY"]], dtype=float) if "UNCERTAINTY" in names else np.full(wl.size, np.nan)
    ndith = np.asarray(t[names["NDITH"]], dtype=int) if "NDITH" in names else np.full(wl.size, -1)
    unit = str(getattr(t[names["WAVELENGTH"]], "unit", "") or "").lower()
    if "ang" in unit or np.nanmedian(wl) > 100:      # Ångström -> µm
        wl = wl / 1e4
    elif "nm" in unit or np.nanmedian(wl) > 10:      # nm -> µm
        wl = wl / 1e3
    gut = (mask % 2 == 0) & (mask < 64) & np.isfinite(sig)   # IRSA-Regel
    if alles:
        return dict(wl=wl, sig=sig, err=err, mask=mask, ndith=ndith, gut=gut)
    return wl[gut], sig[gut]


def linientest(d, lam0_um, fwhm_um=None):
    """Prüft, ob bei lam0 eine Emissionslinie signifikant vorhanden ist.
    Kern = ±1 FWHM (NISP: R≈380 -> FWHM≈λ/380), Kontinuum = Median guter Pixel
    in 1.5–6 FWHM Abstand. Liefert Linien-S/N, maskierte Kernpixel usw."""
    if fwhm_um is None:
        fwhm_um = lam0_um / 380.0
    wl, sig, err, gut = d["wl"], d["sig"], d["err"], d["gut"]
    abst = np.abs(wl - lam0_um)
    kern_alle = abst <= fwhm_um
    kern = kern_alle & gut
    seite = gut & (abst > 1.5 * fwhm_um) & (abst < 6 * fwhm_um)
    res = {"lambda_erwartet_um": round(float(lam0_um), 5),
           "kernpixel": int(kern_alle.sum()), "kernpixel_gut": int(kern.sum()),
           "kernpixel_maskiert": int((kern_alle & ~gut).sum())}
    if kern.sum() == 0 or seite.sum() < 3:
        res["urteil"] = "nicht prüfbar (Kern maskiert oder zu wenig Kontinuum)"
        return res
    kont = float(np.median(sig[seite]))
    streu = float(1.4826 * np.median(np.abs(sig[seite] - kont)))   # robuste Streuung
    ueber = sig[kern] - kont
    e = err[kern] if np.all(np.isfinite(err[kern])) and np.all(err[kern] > 0) else np.full(kern.sum(), streu)
    e = np.sqrt(e ** 2 + streu ** 2)   # Pixelfehler + Systematik (Sprünge im Kontinuum)
    sn = float(ueber.sum() / np.sqrt(np.sum(e ** 2)))
    res.update({"kontinuum": round(kont, 4), "kontinuum_streuung": round(streu, 4),
                "max_ueberschuss_im_kern": round(float(ueber.max()), 4),
                "linien_SN": round(sn, 2)})
    res["urteil"] = "Linie nachgewiesen" if sn >= 5 else "keine signifikante Linie"
    return res


def experiment_spektrum(quelle, z_katalog, out, object_id=None, fluss_katalog=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    out.mkdir(parents=True, exist_ok=True)
    d = lese_spektrum(quelle, alles=True)
    wl, sig = d["wl"][d["gut"]], d["sig"][d["gut"]]
    # 1) Erst prüfen, ob an der erwarteten Stelle überhaupt eine Linie ist
    test = linientest(d, HALPHA_VAC_UM * (1 + z_katalog)) if z_katalog is not None else None
    # Suchfenster: um die Katalog-Erwartung, sonst ganzer roter Grism-Bereich
    if z_katalog is not None:
        erwartet = HALPHA_VAC_UM * (1 + z_katalog)
        fenster = np.abs(wl - erwartet) < 0.03
    else:
        fenster = (wl > 1.25) & (wl < 1.85)
    # 2) Stärkstes Maximum im Suchfenster (nur gute Pixel)
    k = 41
    pad = np.pad(sig, k // 2, mode="edge")
    kont = np.array([np.median(pad[i:i + k]) for i in range(sig.size)])
    rest = sig - kont
    i = np.where(fenster)[0][np.argmax(rest[fenster])]
    s = slice(max(i - 3, 0), i + 4)
    w = np.clip(rest[s], 0, None)
    lam = float(np.sum(wl[s] * w) / np.sum(w)) if w.sum() > 0 else float(wl[i])
    peak = linientest(d, lam)           # ist dieses Maximum selbst signifikant?

    nachgewiesen = peak.get("urteil") == "Linie nachgewiesen"
    z = lam / HALPHA_VAC_UM - 1
    res = {"object_id": object_id, "z_katalog": z_katalog,
           "test_an_katalogposition": test,
           "staerkstes_maximum_um": round(lam, 5), "test_am_maximum": peak,
           "z_aus_halpha": round(z, 4) if nachgewiesen else None,
           "differenz": round(z - z_katalog, 4) if (nachgewiesen and z_katalog is not None) else None,
           "gute_pixel": int(d["gut"].sum()), "pixel_gesamt": int(d["wl"].size)}

    g = d["gut"]
    lk = HALPHA_VAC_UM * (1 + z_katalog) if z_katalog is not None else lam
    prof_x = prof_y = None
    if fluss_katalog and z_katalog is not None and "kontinuum" in (test or {}):
        # Erwartetes Profil: Gauß mit Katalogfluss, FWHM = λ/380 (NISP-Auflösung)
        sig_A = (lk * 1e4 / 380) / 2.3548
        prof_x = np.linspace(lk - 0.012, lk + 0.012, 400)
        prof_y = test["kontinuum"] + (fluss_katalog / 1e-16) / (np.sqrt(2 * np.pi) * sig_A) \
            * np.exp(-0.5 * ((prof_x - lk) * 1e4 / sig_A) ** 2)
        res["erwartete_spitze_ueber_kontinuum"] = round(float(prof_y.max() - test["kontinuum"]), 3)

    fig, (ax, az) = plt.subplots(1, 2, figsize=(12, 4.8), gridspec_kw={"width_ratios": [2, 1]})
    for achse, zoom in [(ax, False), (az, True)]:
        achse.errorbar(d["wl"][g], d["sig"][g], yerr=np.where(np.isfinite(d["err"][g]), d["err"][g], 0),
                       fmt=".", ms=3 if not zoom else 5, lw=0.5, color="black", label="gute Pixel (±1σ)")
        for x in d["wl"][~g]:
            achse.axvspan(x - 0.00067, x + 0.00067, color="#cccccc", lw=0)
        achse.plot([], [], color="#cccccc", lw=6, label="maskierte Pixel")
        if z_katalog is not None:
            achse.axvline(lk, color="#d1495b", ls="--", lw=1, label=f"Hα laut Katalog (z={z_katalog:.4f})")
            for name, l0 in [("[N II]", 0.65852), ("[S II]", 0.67183), ("[O III]", 0.50082), ("Hβ", 0.48627)]:
                lo = l0 * (1 + z_katalog)
                if d["wl"].min() < lo < d["wl"].max():
                    achse.axvline(lo, color="grey", ls=":", lw=0.8)
        if prof_x is not None:
            achse.plot(prof_x, prof_y, color="#d1495b", lw=1.2, alpha=0.8,
                       label=f"erwartetes Hα-Profil\n(Katalogfluss {fluss_katalog:.2e} erg/s/cm²)")
        if nachgewiesen:
            achse.axvline(lam, color="#3a6ea5", lw=1, label=f"gemessene Linie → z={z:.4f}")
        if zoom:
            achse.set_xlim(lk - 0.025, lk + 0.025)
            achse.set_title("Ausschnitt um die erwartete Hα-Linie", fontsize=9)
        else:
            achse.set_ylim(0, (np.nanmax(d["sig"][g]) * 1.4) if g.any() else 1)
            achse.set_ylabel("Signal [10⁻¹⁶ erg s⁻¹ cm⁻² Å⁻¹]")
            achse.legend(fontsize=7.5, loc="upper left")
            titel = (f"Hα nachgewiesen: z = {z:.4f}" if nachgewiesen else
                     "keine signifikante Hα-Linie an der Katalogposition")
            achse.set_title(f"NISP-Spektrum {object_id if object_id else ''} – {titel}", fontsize=9)
        achse.set_xlabel("beobachtete Wellenlänge [µm]")
    fig.tight_layout(); fig.savefig(out / "B_spektrum.png", dpi=150); plt.close(fig)

    (out / "B_ergebnisse.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return res


# ----------------------------------------------------------------------------
# Experiment B+ : Gegentest mit mehreren Linien (für nachgewiesene Kandidaten)
# ----------------------------------------------------------------------------
LINIEN_VAK_A = {"Hβ": 4862.68, "[O III]4960": 4960.30, "[O III]5008": 5008.24,
                "He I 5877": 5877.25, "[O I]6302": 6302.05}


def experiment_mehrlinien(quelle, z_start, out, object_id=None):
    """Gauß-Fit an den Hα+[N II]-Komplex, dann Suche nach weiteren Linien bei
    demselben z. Jede zusätzliche Linie an der richtigen Stelle ist ein
    unabhängiger Beleg für die Rotverschiebung."""
    from scipy.optimize import curve_fit
    out.mkdir(parents=True, exist_ok=True)
    d = lese_spektrum(quelle, alles=True)
    g = d["gut"]
    wl, s, er = d["wl"][g] * 1e4, d["sig"][g], d["err"][g]
    lam0 = 6564.61 * (1 + z_start)

    def modell(x, a, mu, sig, b, c0, c1):
        k = mu / 6564.61
        return (c0 + c1 * (x - lam0) + a * np.exp(-.5 * ((x - mu) / sig) ** 2)
                + b * np.exp(-.5 * ((x - 6585.27 * k) / sig) ** 2)
                + b / 3 * np.exp(-.5 * ((x - 6549.86 * k) / sig) ** 2))
    w = np.abs(wl - lam0) < 450
    p, cov = curve_fit(modell, wl[w], s[w], p0=[.3, lam0, 40, .05, float(np.median(s[w])), 0], sigma=er[w])
    pe = np.sqrt(np.diag(cov))
    z = p[1] / 6564.61 - 1
    fwhm = 2.3548 * abs(p[2])
    inst = p[1] / 380
    v_fwhm = np.sqrt(max(fwhm ** 2 - inst ** 2, 0)) / p[1] * 299792.458
    res = {"object_id": object_id, "z_halpha_fit": round(float(z), 4),
           "z_fehler": round(float(pe[1] / 6564.61), 4),
           "fwhm_beobachtet_A": round(float(fwhm)), "fwhm_instrument_A": round(float(inst)),
           "geschwindigkeitsbreite_kms": round(float(v_fwhm)),
           "halpha_fluss_cgs": float(p[0] * abs(p[2]) * np.sqrt(2 * np.pi) * 1e-16),
           "nii_zu_halpha": round(float(p[3] / p[0]), 2), "weitere_linien": {}}
    for name, l0 in LINIEN_VAK_A.items():
        lo = l0 * (1 + z)
        if not (wl.min() + 150 < lo < wl.max() - 150):
            res["weitere_linien"][name] = "außerhalb des Spektrums"
            continue
        kern = np.abs(wl - lo) < 1.5 * fwhm / 2.3548
        seite = (np.abs(wl - lo) > 2 * fwhm) & (np.abs(wl - lo) < 5 * fwhm)
        if kern.sum() == 0 or seite.sum() < 3:
            res["weitere_linien"][name] = "maskiert"
            continue
        c = np.median(s[seite]); st = 1.4826 * np.median(abs(s[seite] - c))
        ex = s[kern] - c
        sn = ex.sum() / np.sqrt(np.sum(er[kern] ** 2 + st ** 2))
        wpos = np.clip(ex, 0, None)
        cen = float(np.sum(wl[kern] * wpos) / wpos.sum()) if wpos.sum() > 0 else float("nan")
        res["weitere_linien"][name] = {"erwartet_A": round(lo), "schwerpunkt_A": round(cen) if cen == cen else None,
                                       "SN": round(float(sn), 1),
                                       "z": round(cen / l0 - 1, 4) if cen == cen else None,
                                       "nachgewiesen": bool(sn >= 5)}
    (out / "B_mehrlinien.json").write_text(json.dumps(res, indent=2, ensure_ascii=False))
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return res


# ----------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("modus", choices=["links", "katalog", "kandidaten", "spektrum", "mehrlinien"])
    ap.add_argument("--csv", help="Katalog-CSV (Experiment A, offline)")
    ap.add_argument("--datei", help="Spektrumdatei (FITS/VOTable, Experiment B, offline)")
    ap.add_argument("--online", action="store_true", help="Daten direkt von IRSA holen")
    ap.add_argument("--object-id", type=int, help="object_id für Experiment B")
    ap.add_argument("--z-katalog", type=float, help="spe_z aus der Kandidatenliste")
    ap.add_argument("--fluss-katalog", type=float, help="spe_line_flux_gf (erg/s/cm²), zeichnet erwartetes Profil")
    ap.add_argument("--out", default="ergebnisse", help="Ausgabeordner")
    a = ap.parse_args()
    out = Path(a.out)

    if a.modus == "links":
        print("=== Experiment A: Katalog (ADQL) ===\n" + ADQL_KATALOG)
        print("\nBrowser-Link (CSV):\n" + tap_link(ADQL_KATALOG))
        print("\n=== Experiment B1: H-alpha-Kandidaten (ADQL) ===\n" + ADQL_KANDIDATEN)
        print("\nBrowser-Link (CSV):\n" + tap_link(ADQL_KANDIDATEN))
        print("\n=== Experiment B2: Spektrumdatei zu einer object_id ===")
        print(adql_spektrumdatei(123456789).replace("123456789", "<OBJECT_ID>"))
        return

    if a.modus == "katalog":
        if a.online:
            t = tap_query(ADQL_KATALOG)
            out.mkdir(parents=True, exist_ok=True)
            t.write(out / "euclid_katalog.csv", format="ascii.csv", overwrite=True)
        elif a.csv:
            from astropy.table import Table
            t = Table.read(a.csv, format="ascii.csv")
        else:
            sys.exit("Bitte --csv <datei> oder --online angeben.")
        experiment_katalog(t, out)

    elif a.modus == "kandidaten":
        if not a.online:
            sys.exit("Offline: Browser-Link aus 'links' öffnen und CSV ansehen.")
        t = tap_query(ADQL_KANDIDATEN)
        out.mkdir(parents=True, exist_ok=True)
        t.write(out / "halpha_kandidaten.csv", format="ascii.csv", overwrite=True)
        t.pprint(max_width=200)

    elif a.modus == "mehrlinien":
        if not (a.datei and a.z_katalog is not None):
            sys.exit("mehrlinien braucht --datei und --z-katalog")
        experiment_mehrlinien(a.datei, a.z_katalog, out, a.object_id)

    elif a.modus == "spektrum":
        if a.online:
            if a.object_id is None:
                sys.exit("--object-id fehlt (aus 'kandidaten').")
            assoc = tap_query(adql_spektrumdatei(a.object_id))
            if len(assoc) == 0:
                sys.exit("Keine Spektrumdatei zu dieser object_id gefunden.")
            # Pro Objekt gibt es ggf. mehrere Spektren (blaues/rotes Grism).
            # Nimm das, dessen Wellenlängenbereich die erwartete H-alpha-Linie enthält.
            urls = [spektrum_url(p, h) for p, h in zip(assoc["path"], assoc["hdu"])]
            quelle = urls[0]
            for u in urls:
                wl, _ = lese_spektrum(u)
                ziel = HALPHA_VAC_UM * (1 + (a.z_katalog or 1.2))
                if wl.min() < ziel < wl.max():
                    quelle = u
                    break
            print("Spektrum-URL:", quelle)
        elif a.datei:
            quelle = a.datei
        else:
            sys.exit("Bitte --datei <spektrum> oder --online --object-id <ID> angeben.")
        experiment_spektrum(quelle, a.z_katalog, out, a.object_id, a.fluss_katalog)


if __name__ == "__main__":
    main()
