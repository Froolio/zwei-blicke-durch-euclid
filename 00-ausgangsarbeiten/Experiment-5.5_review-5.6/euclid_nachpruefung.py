#!/usr/bin/env python3
"""Nachpruefung des Euclid-DR1-Experiments (Ordner Experiment-5.5).
Aufruf:  python3 euclid_nachpruefung.py <Ordner Experiment-5.5> <ergebnis.json>
Liest nur; schreibt ausschliesslich die JSON-Datei. Braucht numpy, pandas, scipy, astropy."""
import glob, hashlib, json, sys, warnings
from pathlib import Path
import numpy as np, pandas as pd
from astropy.table import Table
from astropy.cosmology import Planck18
from scipy.optimize import curve_fit
warnings.simplefilter("ignore")
HA, DL, C = 0.65646, 13.4, 2.99792458e18           # um, A/Pixel, A/s
HDU = {"K1": 105, "K2": 1868, "K3": 755, "K4": 3654, "K5": 1226, "K6": 4185}
src, ziel = Path(sys.argv[1]), Path(sys.argv[2]); R = {}
R["sha256"] = {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted((src/"data").iterdir())}
cat = pd.read_csv(src/"data/Experiment-A_Katalog.csv", dtype={"object_id": str})
kand = pd.read_csv(src/"data/H-alpha-Galaxien.csv", dtype={"object_id": str})
F = cat.flux_detection_total.where(cat.flux_detection_total > 0)
cat["vis"] = -2.5*np.log10(F) + 23.9
ok = F.notna() & ~(cat.spurious_prob >= .7); gal = ok & ~(cat.point_like_prob > .5); hat = cat.point_like_prob.notna()
flaeche = 2*np.pi*(1-np.cos(np.radians(.25)))*(180/np.pi)**2
def steigung(m):
    e = np.arange(16, 30.01, .5); n, _ = np.histogram(m, e); x = (e[1:]+e[:-1])/2; f = (x >= 20) & (x <= 24) & (n > 0)
    return float(np.polyfit(x[f], np.log10(n[f]), 1)[0]), float(x[n.argmax()])
sek = (((np.arctan2(cat.dec+45.3529, (cat.ra-90.7299)*np.cos(np.radians(45.3529)))+np.pi)//(np.pi/6)).astype(int)).clip(0, 11)
def jack(s, f):
    w = np.array([f(cat[s & (sek != k)]) for k in range(12)]); return float(np.sqrt(11/12*((w-w.mean())**2).sum()))
def block(s):
    d = cat[s]; z = d.phz_median; st, mx = steigung(d.vis)
    return dict(n=int(len(d)), pro_deg2=round(len(d)/flaeche), steigung=round(st, 3), steigung_fehler=round(jack(s, lambda q: steigung(q.vis)[0]), 3),
        maximum=mx, z_median=round(float(z.median()), 2), z_median_fehler=round(jack(s, lambda q: q.phz_median.median()), 3),
        z_gt_1=round(float((z > 1).mean()), 3), z_gt_2=round(float((z > 2).mean()), 3),
        z_sicher_gt_1=round(float((d.phz_95_int_1 > 1).mean()), 3),
        breite95_median=round(float(((d.phz_95_int_2-d.phz_95_int_1)/(1+z)).median()), 2))
R["feld"] = {"original": block(gal), "im_sichtbaren": block(gal & hat), "ohne_point_like_prob": block(gal & ~hat),
    "im_sichtbaren_spur_lt_0.1": block(gal & hat & (cat.spurious_prob < .1)), "original_flag0": block(gal & (cat.det_quality_flag == 0)),
    "alle_bis_24.5": block(gal & (cat.vis <= 24.5)), "sichtbar_bis_24.5": block(gal & hat & (cat.vis <= 24.5))}
R["ohne_plp_auch_ohne_vis_schablone"] = int((gal & ~hat & cat.flux_vis_to_h_templfit.isna()).sum())
R["fluss_det_zu_H"] = {k: round(float((cat[s].flux_detection_total/cat[s].flux_h_templfit).median()), 2) for k, s in (("sichtbar", gal & hat), ("ohne", gal & ~hat))}
R["heller_18"] = dict(alle=int((ok & (cat.vis < 18)).sum()), als_galaxie=int((gal & (cat.vis < 18)).sum()), davon_ohne_plp=int((gal & ~hat & (cat.vis < 18)).sum()))
def lies(p):
    t = Table.read(p); m = np.asarray(t["MASK"]).astype(int); s = np.asarray(t["SIGNAL"], float)
    return dict(wl=np.asarray(t["WAVELENGTH"], float)/1e4, sig=s, err=np.asarray(t["UNCERTAINTY"], float), nd=np.asarray(t["NDITH"]).astype(int), gut=(m % 2 == 0) & (m < 64) & np.isfinite(s))
D = {k: lies(glob.glob(str(src/f"data/spectrumDM*_{h}.xml"))[0]) for k, h in HDU.items()}
def test(d, lam):                                   # Linientest des Originals
    fw = lam/380; a = np.abs(d["wl"]-lam); k = (a <= fw) & d["gut"]; b = d["gut"] & (a > 1.5*fw) & (a < 6*fw)
    if k.sum() == 0 or b.sum() < 3: return None
    c = np.median(d["sig"][b]); st = 1.4826*np.median(np.abs(d["sig"][b]-c)); e = np.sqrt((d["err"][k]**2+st**2).sum())
    return float((d["sig"][k]-c).sum()/e), float(e*DL*1e-16), int(k.sum())
def formal(d):
    v = []
    for x in np.arange(1.25, 1.86, .005):
        a = np.abs(d["wl"]-x) <= x/380
        if (a & d["gut"]).sum() == a.sum(): v.append(np.sqrt((d["err"][a]**2).sum())*DL*1e-16)
    return min(v)
def dazu(d, lam, f):
    s = lam/380/2.3548; q = dict(d); q["sig"] = d["sig"]+f/1e-16/(np.sqrt(2*np.pi)*s*1e4)*np.exp(-.5*((d["wl"]-lam)/s)**2); return q
def synth(d, lo, hi):
    w = (d["wl"] > lo) & (d["wl"] < hi); l = d["wl"][w]*1e4; s = np.interp(d["wl"][w], d["wl"][d["gut"]], d["sig"][d["gut"]])
    return -2.5*np.log10((s*1e-16*l).sum()/(C/l).sum()/3.631e-20)
linien = [.48627, .49603, .50082, .58772, .63021, .65646, .67183, .43417]; R["kandidaten"] = {}
for i, (k, d) in enumerate(D.items()):
    c = kand.iloc[i]; m = cat[cat.object_id == c.object_id].iloc[0]; lam = HA*(1+c.spe_z); sn, fe, _ = test(d, lam)
    h = m.flux_detection_total*m.flux_h_templfit/m.flux_vis_to_h_templfit; hm = -2.5*np.log10(h)+23.9
    pos = [x for x in d["wl"][d["gut"] & (d["wl"] > 1.23) & (d["wl"] < 1.86)] if k != "K4" or all(abs(x-l*2.732) > .035 for l in linien)]
    al = np.array([t[0] for x in pos if (t := test(d, x))])
    fr = [x for x in pos if abs(x-lam) > .02 and (t := test(d, x)) and t[2] >= 4 and abs(t[0]) < 5]
    w = d["gut"] & (d["wl"] > 1.53) & (d["wl"] < 1.87)
    R["kandidaten"][k] = dict(object_id=c.object_id, z_katalog=round(float(c.spe_z), 4), vis=round(float(m.vis), 2), h=round(float(hm), 2), plp=round(float(m.point_like_prob), 3),
        photoz=[round(float(x), 2) for x in (m.phz_median, m.phz_95_int_1, m.phz_95_int_2)], sn_katalog=round(float(c.spe_line_snr_gf)), sn_gemessen=round(sn, 2),
        sn_erwartet=round(float(c.spe_line_flux_gf)/fe, 1), abweichung_sigma=round(float(c.spe_line_flux_gf)/fe-sn, 1),
        rueckgewinnung=round(float(np.mean([test(dazu(d, x, c.spe_line_flux_gf), x)[0] >= 5 for x in fr])), 2),
        fehlalarm_anteil=round(float((al >= 5).mean()), 3), H_spektrum=round(float(synth(d, 1.522, 1.87)), 2),
        kontinuum_zu_photometrie=round(float(np.median(d["sig"][w])/(h*1e-29*C/17714.**2/1e-16)), 1), gute_pixel=int(d["gut"].sum()))
d = D["K6"]; lam = HA*(1+kand.spe_z[5]); ix = np.where(d["gut"] & (abs(d["wl"]-lam) <= lam/380))[0]; q = dict(d); q["gut"] = d["gut"].copy(); q["gut"][ix[d["sig"][ix].argmax()]] = False
R["K6_ohne_hoechstes_pixel"] = round(test(q, lam)[0], 2)
mn = min(formal(d) for d in D.values()); im = kand.spe_line_flux_gf/kand.spe_line_snr_gf
R["katalogfehler"] = dict(kleinster_formaler=float(f"{mn:.2e}"), darunter=int((im < mn).sum()), unter_haelfte=int((im < mn/2).sum()), K5=float(f"{im[4]:.1e}"))
j = kand.merge(cat, on="object_id", how="left"); nam = np.array([f"K{i+1}" for i in range(20)])
R["filter_original"] = nam[(j.spe_z_prob > .95) & (((j.vis > 20) & (j.vis < 24) & ((j.spe_z-j.phz_median).abs() < .3)) | (j.point_like_prob > .9))].tolist()
R["filter_dr1"] = nam[(j.spe_z_prob > .99) & (j.spe_line_flux_gf > 1.5e-16) & (j.point_like_prob < .05)].tolist()
R["photoz_im_95_bereich"] = int(((j.spe_z >= j.phz_95_int_1) & (j.spe_z <= j.phz_95_int_2)).sum())
# K4
d = D["K4"]; g = d["gut"]; W, Y, E = d["wl"][g]*1e4, d["sig"][g], d["err"][g]; L0 = 6564.61*2.732
G = lambda x, a, m, s: a*np.exp(-.5*((x-m)/s)**2)
mod = {"gauss_nii": (lambda x, a, m, s, b, c0, c1: c0+c1*(x-L0)+G(x, a, m, s)+G(x, b, m*6585.27/6564.61, s)+G(x, b/3, m*6549.86/6564.61, s), [.3, L0, 40, .05, .09, 0]),
       "lorentz": (lambda x, a, m, s, c0, c1: c0+c1*(x-L0)+a/(1+((x-m)/s)**2), [.3, L0, 50, .09, 0]),
       "zwei_gauss": (lambda x, a, m, s, a2, s2, c0, c1: c0+c1*(x-L0)+G(x, a, m, s)+G(x, a2, m, s2), [.2, L0, 40, .1, 120, .09, 0])}
w = abs(W-L0) < 450; R["K4"] = {}; dA = Planck18.luminosity_distance(1.732).to("cm").value; kont = float(np.median(Y[abs(W-5100*2.732) < 150])); L51 = 4*np.pi*dA**2*kont*1e-16*5100*2.732
for n, (f, p0) in mod.items():
    p, cv = curve_fit(f, W[w], Y[w], p0=p0, sigma=E[w], maxfev=40000); chi = (((Y[w]-f(W[w], *p))/E[w])**2).sum(); x = np.linspace(L0-450, L0+450, 20001)
    pr = f(x, *p)-p[-2]-p[-1]*(x-L0); hb = x[pr >= pr.max()/2]; fw = hb[-1]-hb[0]; v = np.sqrt(fw**2-(L0/600)**2)/L0*299792.458; fl = np.trapezoid(pr, x)*1e-16; LH = 4*np.pi*dA**2*fl
    R["K4"][n] = dict(z=round(p[1]/6564.61-1, 5), z_fehler=round(float(np.sqrt(cv[1, 1]))/6564.61, 5), chi2=round(float(chi)), chi2_red=round(float(chi/(w.sum()-len(p))), 1), fwhm_A=round(fw), v_kms=round(v), fluss=float(f"{fl:.2e}"),
        ew_ruhe_A=round(fl/1e-16/p[-2]/2.732), M_Halpha=float(f"{10**(7.331+.55*(np.log10(LH)-42)+2.06*(np.log10(v)-3.5)):.1e}"), M_Kontinuum=float(f"{10**6.91*(v/1000)**2*(L51/1e44)**.5:.1e}"))
B0 = 4862.68*2.7316
def hbeta(x, a, m, s, o, c0, c1):
    z = m/4862.68; si = 5008.24*z/480/2.3548; return c0+c1*(x-B0)+G(x, a, m, s)+G(x, o, 5008.24*z, si)+G(x, o/2.98, 4960.30*z, si)
w = (W > 12700) & (W < 14100); p, cv = curve_fit(hbeta, W[w], Y[w], p0=[.1, B0, 60, .02, .12, 0], sigma=E[w], maxfev=40000); s = np.sqrt(np.diag(cv))
R["K4"]["hbeta"] = dict(z=round(p[1]/4862.68-1, 4), z_fehler=round(s[1]/4862.68, 4), OIII_sigma=round(p[3]/s[3], 1), verhaeltnis_Ha_Hb=round(float(6564.61*(1+R["K4"]["lorentz"]["z"])/p[1]), 4))
R["K4"]["rueckblick_Gyr"] = round(float(Planck18.lookback_time(1.732).value), 1); R["K4"]["L5100"] = float(f"{L51:.1e}")
ziel.write_text(json.dumps(R, indent=1, ensure_ascii=False)); print(json.dumps({k: v for k, v in R.items() if k != "sha256"}, indent=1, ensure_ascii=False))
