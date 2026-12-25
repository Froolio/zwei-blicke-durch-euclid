import sys,os; C=sys.argv[1]; part=int(sys.argv[2]); exec(open(C+'/w9/scan9.py').read())
from astropy_healpix import HEALPix
q=lambda k:(lambda m:(int(m[1]),int(m[2])))(re.search(r'Norder=(\d+)/.*Npix=(\d+)',k))
W=[q(x[0]) for x in json.load(open(C+'/hats.json'))['phz_photo_z_wide']]; c=[HEALPix(2**o,order='nested').healpix_to_lonlat(p) for o,p in W]; ra=np.array([x[0].deg for x in c]); de=np.array([x[1].deg for x in c]); W=[w for w,d in zip(W,de) if d<10]; ra,de=ra[de<10],de[de<10]
c3={p>>(2*(o-3)) if o>=3 else None for o,p in W}
def ov(k):
    o,p=q(k); return any((x>>(2*(3-o)))==p for x in c3) if o<=3 else (p>>(2*(o-3))) in c3
G=[x for x in json.load(open(C+'/w9/gaia.json')) if ov(x[0])][part::4]
def rg(g,ix):
    s=[g.column(ix[c]).statistics for c in ('ra','dec','phot_g_mean_mag')]
    if s[2] is not None and s[2].has_min_max and s[2].min>11: return False
    if s[0] is None or not s[0].has_min_max: return True
    m=1.2; return bool(((ra>s[0].min-m/.3)&(ra<s[0].max+m/.3)&(de>s[1].min-m)&(de<s[1].max+m)).any())
def one(a):
    d=read(a[0],a[1],['ra','dec','phot_g_mean_mag','phot_rp_mean_mag','pmra','pmdec'],'stpubdata',rg,tail=400_000); return None if d is None else d[d.phot_g_mean_mag<11]
t=time.time()
with ThreadPoolExecutor(8) as ex: d=pd.concat([x for x in ex.map(one,G) if x is not None])
d.to_parquet(f'{C}/w9/sgaia_{part}.parquet'); print('Gaia',part,len(G),len(d),(d.phot_g_mean_mag<10).sum(),round(time.time()-t),flush=True)
