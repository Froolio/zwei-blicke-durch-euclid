import sys,os; C=sys.argv[1]; part=int(sys.argv[2]); exec(open(C+'/w9/scan9.py').read())
from astropy.io import fits
E=json.load(open(C+'/w9/eff.json')); E=[x for x in E if ('COVERAGE-WL' if part<4 else 'COVERAGE-CL') in x[0]][part%4::8]; v='WL' if part<4 else 'CL'
def one(a):
    k,n=a; h=get(k,0,min(n,20000))
    j=h.find(b'XTENSION'); e=j
    while b'END     ' not in h[e:e+2880]: e+=2880
    x=np.frombuffer(h[e+2880:e+2880+12],dtype='>i8,>f4')['f0'][0]
    from astropy_healpix import HEALPix
    if HEALPix(16384,order='nested').healpix_to_lonlat(int(x))[1].deg>10: return None
    f=fits.open(io.BytesIO(h+get(k,20000,n) if n>20000 else h)); p=f[1].data; g=f[2].data; o=np.asarray(g['OBJECT_ID']).astype('i8'); w=np.asarray(g['EFF_COV_FLAG'])
    return np.asarray(p['PIXEL']).astype('i8'),np.asarray(p['WEIGHT']).astype('f4'),o[w==0],len(o),np.unique(w)[:5]
t=time.time()
with ThreadPoolExecutor(24) as ex: R=[r for r in ex.map(one,E) if r is not None]
np.savez(f'{C}/w9/smask_{v}_{part%4}.npz',pix=np.concatenate([r[0] for r in R]),wt=np.concatenate([r[1] for r in R]),ids0=np.concatenate([r[2] for r in R]))
print(v,part,len(E),len(R),sum(r[3] for r in R),sum(len(r[2]) for r in R),set(np.concatenate([r[4] for r in R]).tolist()),round(time.time()-t),flush=True)
