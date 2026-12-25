import sys,os; C=sys.argv[1]; part=int(sys.argv[2]); exec(open(C+'/w9/scan9.py').read())
from astropy.io import fits
k='dr1/spectro/redux/iron/zcatalog/v1/zall-pix-iron.fits'; h=get(k,0,400000,'desidata'); j=h.find(b'XTENSION'); e=j
while b'END     ' not in h[e:e+2880]: e+=2880
H=fits.Header.fromstring(h[j:e+2880].decode('ascii')); o=e+2880; w,n=H['NAXIS1'],H['NAXIS2']
H['NAXIS2']=0; H['PCOUNT']=0; dt=fits.BinTableHDU.from_columns(fits.ColDefs(fits.BinTableHDU(header=H,data=None).columns)).columns.dtype if False else None
off=0; F={}
for i in range(1,H['TFIELDS']+1):
    m=re.match(r'(\d*)([A-Z])',H[f'TFORM{i}'].strip()); r=int(m[1] or 1); s={'L':1,'B':1,'I':2,'J':4,'K':8,'E':4,'D':8,'A':1}[m[2]]; F[H[f'TTYPE{i}']]=(off,r,m[2]); off+=r*s
assert off==w,(off,w)
ty={'E':'>f4','D':'>f8','K':'>i8','J':'>i4','I':'>i2','B':'u1','L':'S1'}
use=['TARGETID','Z','ZWARN','DELTACHI2','SPECTYPE','OBJTYPE','MEAN_FIBER_RA','MEAN_FIBER_DEC','ZCAT_PRIMARY','COADD_FIBERSTATUS']
D=np.dtype({'names':use,'formats':[f'S{F[c][1]}' if F[c][2]=='A' else ty[F[c][2]] for c in use],'offsets':[F[c][0] for c in use],'itemsize':w})
bl=80000; S=list(range(0,n,bl))[part::4]
def one(a):
    b=min(n,a+bl); x=np.frombuffer(get(k,o+a*w,o+b*w,'desidata'),D); x=x[(x['ZWARN']==0)&(x['SPECTYPE']==b'GALAXY')&(x['OBJTYPE']==b'TGT')&(x['DELTACHI2']>40)&(x['COADD_FIBERSTATUS']==0)&(x['ZCAT_PRIMARY']==b'T')&(x['MEAN_FIBER_DEC']>10)&(x['Z']>.1)&(x['Z']<1.5)]
    return pd.DataFrame({'ra':x['MEAN_FIBER_RA'].astype('f8'),'dec':x['MEAN_FIBER_DEC'].astype('f8'),'z':x['Z'].astype('f8')})
t=time.time()
with ThreadPoolExecutor(8) as ex: d=pd.concat(ex.map(one,S))
d.to_parquet(f'{C}/w9/desi_{part}.parquet'); print('DESI',part,n,len(d),round(time.time()-t),flush=True)
