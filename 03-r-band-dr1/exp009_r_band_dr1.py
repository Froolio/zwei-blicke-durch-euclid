# Von Hand vorangestellt: erzeugt .cache/hats.json (Dateiliste des Katalogs), das die folgenden Schritte lesen.
# Im Original stammt die Liste aus einer Zelle, die danach abgebrochen wurde und deshalb im Export fehlt.
import re,urllib.request,urllib.parse,io,os,time,json,numpy as np,pandas as pd,pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); B='nasa-irsa-euclid-dr1'
def get(u,r=None):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'Range':r} if r else {}),timeout=60).read()
        except Exception:
            if t==3: raise
            time.sleep(1)
def ls(pre,delim=False):
    out=[];P=[];tok=''
    while True:
        x=get(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix={pre}'+('&delimiter=/' if delim else '')+(f'&continuation-token={urllib.parse.quote(tok)}' if tok else '')).decode(); out+=[(k,int(s)) for k,s in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)]; P+=re.findall(r'<CommonPrefixes><Prefix>([^<]*)',x); m=re.search(r'<NextContinuationToken>([^<]*)',x)
        if not m: return (P,out) if delim else out
        tok=m[1]
R='contributed/dr1/hats/reformatted_catalogs/'
print('merged',ls('contributed/dr1/hats/',True)[0]); names=[p.split('/')[-2] for p in ls(R,True)[0]]; print(names)
S={}
for n in names:
    if re.search('phz_photo_z|mer_catalogue|mer_cat',n):
        k=[x for x in ls(R+n+'/') if 'Npix' in x[0]]; S[n]=k; print(n,len(k),round(sum(x[1] for x in k)/1e9,1),'GB')
json.dump(S,open(C+'/hats.json','w'))


#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 02:07 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · succeeded ─────────────────────────────────────────────
import os,textwrap
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); os.makedirs(C+'/w9',exist_ok=True)
open(C+'/w9/scan9.py','w').write(textwrap.dedent('''
import re,urllib.request,io,os,time,json,sys,http.client,ssl,threading,numpy as np,pandas as pd,pyarrow.parquet as pq,pyarrow as pa
from concurrent.futures import ThreadPoolExecutor
pa.set_cpu_count(1)
B='nasa-irsa-euclid-dr1'
def get(k,a,b,B=B):
    for t in range(6):
        try: return urllib.request.urlopen(urllib.request.Request(f'https://{B}.s3.amazonaws.com/{k}',headers={'Range':f'bytes={a}-{b-1}'}),timeout=60).read()
        except Exception:
            if t==5: raise
            time.sleep(.5*2**t)
class RF(io.RawIOBase):
    def __init__(s,k,n,B=B,tail=100_000): s.k,s.n,s.p,s.B,s.c=k,n,0,B,[]; s.load(max(0,n-tail),n)
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def tell(s): return s.p
    def load(s,a,b): s.c.append((a,b,get(s.k,a,b,s.B)))
    def readinto(s,b):
        n=min(len(b),s.n-s.p)
        if n<=0: return 0
        for a,e,d in s.c:
            if a<=s.p and s.p+n<=e: x=d[s.p-a:s.p-a+n]; break
        else: x=get(s.k,s.p,s.p+n,s.B)
        b[:len(x)]=x; s.p+=len(x); return len(x)
def read(k,n,cols,B=B,rgs=None,gap=200_000,tail=100_000):
    f0=RF(k,n,B,tail); f=pq.ParquetFile(f0,pre_buffer=False); md=f.metadata; o=[]
    for i in range(md.num_row_groups):
        g=md.row_group(i); ix={g.column(j).path_in_schema:j for j in range(md.num_columns)}
        if rgs and not rgs(g,ix): continue
        R=[]
        for c in cols:
            q=g.column(ix[c]); z=min(q.dictionary_page_offset or q.data_page_offset,q.data_page_offset); R.append((z,z+q.total_compressed_size))
        R.sort(); M=[list(R[0])]
        for a,e in R[1:]:
            if a-M[-1][1]<gap: M[-1][1]=max(e,M[-1][1])
            else: M.append([a,e])
        for a,e in M: f0.load(a,e)
        o.append(f.read_row_group(i,columns=cols,use_threads=False).to_pandas()); f0.c=f0.c[:1]
    return pd.concat(o,ignore_index=True) if o else None
'''))
exec(open(C+'/w9/scan9.py').read())
def ls(b,p):
    x=urllib.request.urlopen(f'https://{b}.s3.amazonaws.com/?list-type=2&delimiter=/&prefix={p}',timeout=30).read().decode(); return re.findall(r'<CommonPrefixes><Prefix>([^<]*)',x),[(k.split('/')[-1],round(int(s)/1e9,2)) for k,s in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)]
for p in ('dr1/','dr1/spectro/redux/iron/zcatalog/','dr1/spectro/redux/iron/zcatalog/v1/','dr1/survey/catalogs/dr1/LSS/iron/LSScats/v1.5/'): print(p,*ls('desidata',p))
S=json.load(open(C+'/hats.json')); W=S['phz_photo_z_wide']; rng=np.random.default_rng(1); T=[W[i] for i in rng.permutation(len(W))[:64]]
cols=['ra_from_object_id','dec_from_object_id','object_id','phz_median','photometric_system','phz_classification','phz_flags','tom_bin_id','best_chi2','flux_vis_unif','flux_r_ext_megacam_unif','flux_g_ext_hsc_unif','flux_i_ext_panstarrs_unif','flux_r_ext_decam_unif','flux_i_ext_decam_unif']
t=time.time()
with ThreadPoolExecutor(32) as ex: R=list(ex.map(lambda a:read(a[0],a[1],cols),T))
D=pd.concat(R); print(round(time.time()-t,1),'s für 64 Dateien',len(D),'Zeilen; Hochrechnung',len(D)/64*len(W)/1e6,'Mio.',D.memory_usage(deep=True).sum()/1e6); print(D.dtypes); print(D.isna().mean().round(2)); print(D.photometric_system.value_counts(),D.phz_classification.value_counts().head(),D.tom_bin_id.value_counts().head(20))
print([ (x.dec_from_object_id.mean().round(1),x.photometric_system.iloc[0],len(x)) for x in R][:30])

# ── added by Claude Science, not run in the chat ──
# These cells ran in separate Python sessions. Each __variables__ call simulates a session switch by saving, clearing or restoring variables (keep and back are cell numbers).
# If you re-run this file, the working directory, global random seeds, open figures and library settings will still carry over between cells.
def __variables__(keep, names, back, saved={}):
    now = __import__("sys")._getframe(1).f_locals
    if keep:
        saved[keep] = {**now}
    for n in names.split():
        now.pop(n, None)
    now.update({**saved.pop(back, {}), **now})

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C R S W ex p t", back=0)

# ── cell 2 · succeeded ─────────────────────────────────────────────
import os,textwrap,subprocess,sys,time,glob
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
open(C+'/w9/wide9.py','w').write(textwrap.dedent('''
import sys,os,traceback; C=sys.argv[1]; part=int(sys.argv[2]); exec(open(C+'/w9/scan9.py').read())
from astropy_healpix import HEALPix
W=json.load(open(C+'/hats.json'))['phz_photo_z_wide']; W=[W[i] for i in np.random.default_rng(9).permutation(len(W))][part::4]
def dec(k):
    m=re.search(r'Norder=(\\d+)/.*Npix=(\\d+)',k); return HEALPix(2**int(m[1]),order='nested').healpix_to_lonlat(int(m[2]))[1].deg
base=['ra_from_object_id','dec_from_object_id','phz_median','photometric_system','phz_classification','phz_flags','best_chi2','flux_vis_unif']
N=base+['object_id','flux_r_ext_megacam_unif','flux_g_ext_hsc_unif','flux_i_ext_panstarrs_unif']; S=base+['flux_r_ext_decam_unif','flux_i_ext_decam_unif']
def one(a):
    k,n=a; nord=dec(k)>10; d=read(k,n,N if nord else S); tot=len(d); d=d[(d.phz_classification==2)&(d.phz_flags==0)&(d.flux_vis_unif>.575)].copy()
    d.columns=[{'ra_from_object_id':'ra','dec_from_object_id':'dec','phz_median':'z','photometric_system':'sys','best_chi2':'chi2','flux_vis_unif':'vis','flux_r_ext_megacam_unif':'r','flux_r_ext_decam_unif':'r','flux_g_ext_hsc_unif':'g','flux_i_ext_panstarrs_unif':'i','flux_i_ext_decam_unif':'i'}.get(c,c) for c in d]; d=d.drop(columns=['phz_classification','phz_flags'])
    for c in ('z','chi2','vis','r','g','i'):
        if c in d: d[c]=d[c].astype('float32')
    d['sys']=d.sys.astype('int8'); full=len(d); h=None
    if not nord:
        q=d[(d.vis>.912)&(d.r!=0)]; rv=q.r/q.vis; h=[len(q),int((rv>2).sum()),int((rv>1.6).sum()),int((rv>1.4).sum()),np.histogram(q.z,np.arange(-.005,6.02,.01))[0]]
        d=d[(d.vis>.912)&((d.r/d.vis>1.4)|(np.random.default_rng(int(d.ra.sum()) if len(d) else 0).random(len(d))<.05))]
    return nord,tot,full,h,d
bs=160; t0=time.time(); st=[]
for b in range(0,len(W),bs):
    f=f'{C}/w9/p{part}_{b:05d}'
    if os.path.exists(f+'.ok'): continue
    with ThreadPoolExecutor(24) as ex: R=list(ex.map(one,W[b:b+bs]))
    for q,s in ((True,'N'),(False,'S')):
        x=[r[4] for r in R if r[0]==q and len(r[4])]
        if x: pd.concat(x,ignore_index=True).to_parquet(f+f'_{s}.parquet',index=False)
    h=[r[3] for r in R if r[3]]; json.dump(dict(totN=sum(r[1] for r in R if r[0]),totS=sum(r[1] for r in R if not r[0]),fullN=sum(r[2] for r in R if r[0]),h=[int(sum(x[i] for x in h)) for i in range(4)] if h else [0]*4,zh=(sum(x[4] for x in h).tolist() if h else [0]*602)),open(f+'.ok','w'))
    print(part,b,len(W),round(time.time()-t0),flush=True)
'''))
P=[subprocess.Popen([sys.executable,C+'/w9/wide9.py',C,str(i)],stdout=open(f'{C}/w9/log{i}','w'),stderr=subprocess.STDOUT) for i in range(4)]
t=time.time()
while any(p.poll() is None for p in P): time.sleep(5)
print([p.returncode for p in P],round(time.time()-t),'s')
for i in range(4): print(open(f'{C}/w9/log{i}').read()[-300:])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C P T p", back=0)

# ── cell 3 · succeeded ─────────────────────────────────────────────
import os,io,re,urllib.request
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); exec(open(C+'/w9/scan9.py').read())
from astropy.io import fits
def L(p,delim=True,sa=''):
    out=[];P=[];tok=''
    while True:
        x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix={p}'+('&delimiter=/' if delim else '')+(f'&continuation-token={urllib.parse.quote(tok)}' if tok else ''),timeout=60).read().decode(); P+=re.findall(r'<CommonPrefixes><Prefix>([^<]*)',x); out+=[(k,int(s)) for k,s in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)]; m=re.search(r'<NextContinuationToken>([^<]*)',x)
        if not m: return P,out
        tok=m[1]
import urllib.parse
P,o=L('dr1/VMPZ_EFFECTIVE_COVERAGE/'); print(len(P),P[:2],P[-2:],o[:3]); T=[p.split('/')[-2] for p in P]; json.dump(T,open(C+'/w9/tiles.json','w'))
_,f=L(P[-1],False); print(f[:6])
k,n=[x for x in f if x[0].endswith('.fits')][0]; h=fits.open(io.BytesIO(get(k,0,n))); h.info(); print(h[1].columns, h[1].header.tostring(sep='\n')[:1500]); print(h[2].columns if len(h)>2 else ''); print(h[2].data[:3] if len(h)>2 else '')
_,f=L('dr1/VMPZ_HEALPIX_INFO_MAP/'+T[-1]+'/',False); print([x for x in f if 'PSART' in x[0]])
print(L('dr1/catalogs/')[0])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C L _ ex f h k p t", back=0)

# ── cell 4 · succeeded ─────────────────────────────────────────────
import os,io,re,urllib.request,urllib.parse,collections
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); exec(open(C+'/w9/scan9.py').read())
def L(b,p):
    out=[];tok=''
    while True:
        x=urllib.request.urlopen(f'https://{b}.s3.amazonaws.com/?list-type=2&prefix={p}'+(f'&continuation-token={urllib.parse.quote(tok)}' if tok else ''),timeout=60).read().decode(); out+=[(k,int(s)) for k,s in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)]; m=re.search(r'<NextContinuationToken>([^<]*)',x)
        if not m: return out
        tok=m[1]
with ThreadPoolExecutor(3) as ex:
    e=ex.submit(L,B,'dr1/VMPZ_EFFECTIVE_COVERAGE/'); g=ex.submit(L,'stpubdata','gaia/gaia_dr3/public/hats/gaia/dataset/')
    h=get('dr1/spectro/redux/iron/zcatalog/v1/zall-pix-iron.fits',0,200000,'desidata')
    e=[x for x in e.result() if x[0].endswith('.fits')]; g=[x for x in g.result() if 'Npix' in x[0]]
json.dump(e,open(C+'/w9/eff.json','w')); json.dump(g,open(C+'/w9/gaia.json','w'))
print(len(e),sum(x[1] for x in e)/1e9,collections.Counter(re.search(r'COVERAGE-?(\w*?)_',x[0].split('/')[-1])[1] for x in e)); print(len(g),sum(x[1] for x in g)/1e9,g[:1])
from astropy.io import fits
f=fits.open(io.BytesIO(h),ignore_missing_end=True); 
j=h.find(b'XTENSION'); t=h[j:].decode('ascii','replace'); print(re.findall(r"(NAXIS[12]\s*=\s*\d+)",t)[:3],[x for x in re.findall(r"TTYPE\d+\s*= '(\w+)",t) if x in('TARGETID','Z','ZWARN','SPECTYPE','DELTACHI2','MEAN_FIBER_RA','MEAN_FIBER_DEC','TARGET_RA','TARGET_DEC','ZCAT_PRIMARY','OBJTYPE','COADD_FIBERSTATUS')]); print(j)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C P f i j o p t", back=0)

# ── cell 5 · succeeded ─────────────────────────────────────────────
import os,subprocess,sys,time
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
def run(jobs):
    P=[subprocess.Popen([sys.executable,f'{C}/w9/{s}.py',C,str(i)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for s,i in jobs]
    for p,j in zip(P,jobs): o=p.communicate()[0]; print(j,p.returncode,o[-600:],flush=True)
t=time.time(); run([('desi9',i) for i in range(4)]); print(round(time.time()-t),flush=True)
run([('gaia9',i) for i in range(4)]); print(round(time.time()-t),flush=True)
run([('mask9',i) for i in range(4)]); print(round(time.time()-t),flush=True)
run([('mask9',i) for i in range(4,8)]); print(round(time.time()-t))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D e f g h i k n o p sys", back=0)

# ── cell 6 · succeeded ─────────────────────────────────────────────
import os,glob,json,time,numpy as np,pandas as pd,pyarrow.parquet as pq
from scipy.spatial import cKDTree
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); t0=time.time(); ok=[json.load(open(f)) for f in glob.glob(C+'/w9/*.ok')]
print('Zeilen gesamt Nord',sum(o['totN'] for o in ok),'Süd',sum(o['totS'] for o in ok),'Nord Galaxien <24,5',sum(o['fullN'] for o in ok)); hs=np.sum([o['h'] for o in ok],0); print('Süd <24: n, r/VIS>2, >1.6, >1.4',hs,(hs[1:]/hs[0]).round(5)); zS=np.sum([o['zh'] for o in ok],0)
F=sorted(glob.glob(C+'/w9/p*_N.parquet')); D=pd.concat([pq.read_table(f,columns=['object_id','ra','dec','z','sys','vis','r','i','chi2'],use_threads=True).to_pandas() for f in F],ignore_index=True)
print(len(D),'doppelte Kennungen',D.object_id.duplicated().sum(),'r=0:',(D.r==0).mean().round(4),D.sys.value_counts().to_dict(),round(time.time()-t0),flush=True)
D=D[D.r!=0].drop_duplicates('object_id').reset_index(drop=True)
M=np.concatenate([np.load(f'{C}/w9/mask_WL_{i}.npz')['ids0'] for i in range(4)]); M.sort()
k=np.searchsorted(M,D.object_id.values); k[k==len(M)]=0; D['eff']=M[k]!=D.object_id.values
D['rv']=D.r/D.vis; D['iv']=D.i/D.vis; D.to_parquet(C+'/w9/nord.parquet',index=False); print('gespeichert',len(D),round(time.time()-t0),flush=True)
A=D[D.vis>.912]; print('Nord <24:',len(A),'Maske (WL) behält',A.eff.mean().round(4))
for g in (1.4,1.6,2,3.5): q=A.rv>g; print(f'r/VIS>{g}: n={q.sum()} Anteil {q.mean():.5f}; mit Maske {(q&A.eff).sum()} Anteil {(A.rv[A.eff]>g).mean():.5f}; übersteht {A.eff[q].mean():.4f}')
q=D.rv>1.6; print('bis 24.5:',len(D),'r/VIS>1.6',q.mean().round(5),'übersteht',D.eff[q].mean().round(4),'Anteil nach Maske',(D.rv[D.eff]>1.6).mean().round(5))
def ue(q): q=q.round(2); s=q.between(3.595,3.695).sum(); e=(q.between(3.395,3.595).sum()+q.between(3.695,3.895).sum())/4; return int(s),float(e),round(float(s/max(e,1)),3)
print('Häufung 3,64:',ue(A.z),'nach Maske',ue(A.z[A.eff]),'unter r/VIS>2',ue(A.z[A.rv>2])); print('r/VIS Quantile',A.rv.quantile([.001,.01,.5,.9,.99,.995,.999]).round(3).tolist())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D L T e f g i j k n q s sys t0", back=0)

# ── cell 7 · succeeded ─────────────────────────────────────────────
import os,glob,json,time,numpy as np,pandas as pd
from scipy.spatial import cKDTree
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); t0=time.time()
D=pd.read_parquet(C+'/w9/nord.parquet',columns=['object_id','ra','dec','z','vis','rv','iv','eff','sys','chi2']); D=D[D.vis>.912].reset_index(drop=True); D['ra']%=360
Ga=pd.concat([pd.read_parquet(f) for f in glob.glob(C+'/w9/gaia_*.parquet')]); Ga.to_parquet(C+'/w9/gaia_alle.parquet')
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
ch=lambda s:2*np.sin(np.radians(s/3600)/2)
def kr(d,gmax=10,rmin=20,rmax=300,b=4):
    s=Ga[Ga.phot_g_mean_mag<gmax]; L=cKDTree(xyz(s.ra.values,s.dec.values)).query_ball_point(xyz(d.ra.values,d.dec.values),ch(rmax),workers=4); i=np.repeat(np.arange(len(d)),[len(l) for l in L]); j=np.array([q for l in L for q in l],int)
    dy=(d.dec.values[i]-s.dec.values[j])*3600; dx=((d.ra.values[i]-s.ra.values[j]+180)%360-180)*3600*np.cos(np.radians(s.dec.values[j])); m=np.hypot(dx,dy)>rmin; i,dx,dy=i[m],dx[m],dy[m]; c0=(abs(dx)<b)|(abs(dy)<b); u,v=(dx+dy)/2**.5,(dx-dy)/2**.5; c1=(abs(u)<b)|(abs(v)<b); return len(np.unique(i[c0])),len(np.unique(i[c1]))
def pr(n,d,**k): a,b=kr(d,**k); print('Kreuz',n,len(d),a,b,round(a/max(b,1),2),'Anteil',round(a/len(d),4),flush=True)
X=D[D.rv>2]; N=D[D.rv<1.2].sample(400000,random_state=1)
pr('r/VIS>2',X); pr('normal',N); pr('r/VIS>2, übersteht Maske',X[X.eff]); pr('normal, übersteht Maske',N[N.eff]); pr('r/VIS>2 übersteht, G<13 ab 10"',X[X.eff],gmax=13,rmin=10); pr('r/VIS>2, G<13 ab 10"',X,gmax=13,rmin=10); pr('normal, G<13 ab 10"',N,gmax=13,rmin=10)
s=Ga[Ga.phot_g_mean_mag<13]; T=cKDTree(xyz(s.ra.values,s.dec.values))
for n,d in (('r/VIS>2',X),('übersteht',X[X.eff]),('normal',N)): q=T.query(xyz(d.ra.values,d.dec.values),workers=4)[0]*206265; print('Abstand zu G<13',n,np.quantile(q,[.1,.25,.5,.75]).round(),'<60":',(q<60).mean().round(3))
E=pd.concat([pd.read_parquet(f) for f in glob.glob(C+'/w9/desi_?.parquet')]); q,j=cKDTree(xyz(E.ra.values,E.dec.values)).query(xyz(D.ra.values,D.dec.values),distance_upper_bound=ch(.5),workers=4); m=np.isfinite(q); G=D[m].copy(); G['zs']=E.z.values[j[m]]; G['bad']=abs(G.z-G.zs)/(1+G.zs)>.15; G.to_parquet(C+'/w9/desi_treffer.parquet'); print('DESI-Treffer',len(G),round(time.time()-t0))
def ci(a,n,b,k,B=4000):
    r=np.random.default_rng(0); x=r.beta(a+.5,n-a+.5,B)/r.beta(b+.5,k-b+.5,B); return np.quantile(x,[.025,.975]).round(1)
for nm,g in (('alle',G),('nach Maske',G[G.eff]),('ausgeblendet',G[~G.eff])):
    f=g.rv>1.6; a,n,b,k=int(g.bad[f].sum()),int(f.sum()),int(g.bad[~f].sum()),int((~f).sum()); print(nm,'r/VIS>1,6:',a,n,round(a/n,4),'| sonst',b,k,round(b/k,4),'| Verhältnis',round(a/n/(b/k),2),ci(a,n,b,k),'| Anteil aller Fehler in Regel',round(a/(a+b),3))
for lo,hi in ((1.2,1.4),(1.4,1.6),(1.6,2),(2,3.5),(3.5,1e9)): f=(G.rv>lo)&(G.rv<=hi); print('r/VIS',lo,hi,int(f.sum()),G.bad[f].mean().round(3))
f=G.rv<0; print('r/VIS<0',f.sum(),G.bad[f].mean()); f=(G.rv<.3); print('r/VIS<0.3',f.sum(),G.bad[f].mean().round(3)); f=G.iv>3.5; print('i/VIS>3,5',f.sum(),G.bad[f].mean().round(3))
print('Anteil DESI bei r/VIS>2 mit Maske',(G.rv>2).mean(),G.eff.mean(),round(time.time()-t0))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C L P S d f g j k m p s", back=0)

# ── cell 8 · succeeded ─────────────────────────────────────────────
import os,re
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); exec(open(C+'/w9/scan9.py').read())
S=json.load(open(C+'/hats.json'))['mer_catalogue_wide_survey']; from astropy_healpix import HEALPix
def dec(k): m=re.search(r'Norder=(\d+)/.*Npix=(\d+)',k); return HEALPix(2**int(m[1]),order='nested').healpix_to_lonlat(int(m[2]))[1].deg
Nn=[x for x in S if dec(x[0])>10]; print(len(Nn),sum(x[1] for x in Nn)/1e9)
f=pq.ParquetFile(RF(*Nn[5],tail=3_000_000)); md=f.metadata; g=md.row_group(0); ix={g.column(j).path_in_schema:g.column(j).total_compressed_size for j in range(md.num_columns)}; print(md.num_rows,md.num_row_groups)
print([(c,s) for c,s in ix.items() if re.search('megacam|flag|spurious|object_id|tile',c)])
p=L=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&max-keys=1000&delimiter=/&start-after=dr1/VMPZ_HEALPIX_INFO_MAP/1021&prefix=dr1/VMPZ_HEALPIX_INFO_MAP/').read().decode(); P=re.findall(r'<CommonPrefixes><Prefix>([^<]*)',p); print(len(P),P[0],P[-1])
x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix={P[len(P)//2]}').read().decode(); print([k for k in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)',x) if 'PSART' in k[0]])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D M N R S T X a d dec e ex f g k m p s t t0 x", back=0)

# ── cell 9 · succeeded ─────────────────────────────────────────────
import os,re,glob,urllib.parse
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); exec(open(C+'/w9/scan9.py').read()); from astropy_healpix import HEALPix; from astropy.io import fits
t0=time.time()
def dec(k): m=re.search(r'Norder=(\d+)/.*Npix=(\d+)',k); return HEALPix(2**int(m[1]),order='nested').healpix_to_lonlat(int(m[2]))[1].deg
D=pd.read_parquet(C+'/w9/nord.parquet',columns=['object_id','ra','dec','z','vis','rv','iv','eff']); D=D[D.vis>.912]; X=D[D.rv>2].assign(gr='X'); N=D[D.rv<1.2].sample(400000,random_state=1).assign(gr='N'); V=pd.concat([X,N]).reset_index(drop=True); ids=np.sort(V.object_id.values); del D
S=[x for x in json.load(open(C+'/hats.json'))['mer_catalogue_wide_survey'] if dec(x[0])>10]
co=['object_id','flag_r_ext_megacam','flag_i_ext_panstarrs','spurious_flag','det_quality_flag','flux_r_ext_megacam_2fwhm_aper','fluxerr_r_ext_megacam_2fwhm_aper','tileid']
def one(a):
    d=read(a[0],a[1],co,tail=3_000_000); k=np.searchsorted(ids,d.object_id.values); k[k==len(ids)]=0; return d[ids[k]==d.object_id.values]
with ThreadPoolExecutor(12) as ex: M=pd.concat(ex.map(one,S)).drop_duplicates('object_id')
V=V.merge(M,on='object_id',how='left'); V.to_parquet(C+'/w9/auswahl.parquet'); print(len(V),'im Messkatalog',V.tileid.notna().mean(),round(time.time()-t0),flush=True)
V=V[V.tileid.notna()]
for g,d in V.groupby('gr'):
    print(g,len(d),'r-Marke gesetzt',(d.flag_r_ext_megacam!=0).mean().round(3),'spurious',(d.spurious_flag!=0).mean().round(3),'det_quality!=0',(d.det_quality_flag!=0).mean().round(3),'r-Fehler>0',(d.fluxerr_r_ext_megacam_2fwhm_aper>0).mean().round(4),'r gemessen',d.flux_r_ext_megacam_2fwhm_aper.notna().mean().round(4),'S/N Median',(d.flux_r_ext_megacam_2fwhm_aper/d.fluxerr_r_ext_megacam_2fwhm_aper).median().round(1)); print('  ',d.flag_r_ext_megacam.value_counts(normalize=True).head(8).round(3).to_dict()); e=d[d.eff]; print('   nach Maske: r-Marke',(e.flag_r_ext_megacam!=0).mean().round(3),e.flag_r_ext_megacam.value_counts(normalize=True).head(6).round(3).to_dict(),'spurious',(e.spurious_flag!=0).mean().round(3))
T=[f'{int(x)}' for x in sorted(V.tileid.astype('int64').unique())]; print(len(T),'Kacheln',T[:2])
def ps(t):
    x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=dr1/VMPZ_HEALPIX_INFO_MAP/{t}/',timeout=60).read().decode(); k=[(k,int(s)) for k,s in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x) if 'PSART' in k and k.endswith('.fits')]
    if not k: return None
    f=fits.open(io.BytesIO(get(urllib.parse.quote(k[-1][0]),0,k[-1][1]))); d=f[1].data; return np.asarray(d.field(0)).astype('i8'),np.asarray(d.field(1)).astype('f4'),f[1].header.get('NSIDE'),f[1].header.get('ORDERING')
with ThreadPoolExecutor(48) as ex: R=list(ex.map(ps,T))
R=[r for r in R if r]; print('PSART',len(R),{(r[2],r[3]) for r in R},round(time.time()-t0)); p=np.concatenate([r[0] for r in R]); w=np.concatenate([r[1] for r in R]); np.savez(C+'/w9/psart.npz',p=p,w=w); print(len(p),np.unique(w)[:10],(w>0).mean())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D Ga L N P R S W X _ a b d dec e g hi i j k lo n nm o q s t xyz", back=0)

# ── cell 10 · succeeded ────────────────────────────────────────────
import os,numpy as np,pandas as pd
from scipy.spatial import cKDTree
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
D=pd.read_parquet(C+'/w9/nord.parquet',columns=['ra','dec','z','vis','rv','eff']); D=D[D.vis>.912]; X=D[(D.rv>2)]; Ga=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec'])
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
def pairs(d,s,R):
    L=cKDTree(xyz(s.ra.values,s.dec.values)).query_ball_point(xyz(d.ra.values,d.dec.values),2*np.sin(np.radians(R/3600)/2),workers=4); i=np.repeat(np.arange(len(d)),[len(l) for l in L]); j=np.array([q for l in L for q in l],int); return i,j,((d.ra.values[i]-s.ra.values[j]+180)%360-180)*3600*np.cos(np.radians(s.dec.values[j])),(d.dec.values[i]-s.dec.values[j])*3600
rm=lambda g:1.2*60*(-.01972*g**3+.65849*g**2-7.31734*g+27.75053)
for lo,hi in ((0,6),(6,7),(7,8),(8,9),(9,10),(10,11),(11,12),(12,13)):
    s=Ga[Ga.phot_g_mean_mag.between(lo,hi)]
    for nm,d in (('alle',X),('übersteht',X[X.eff])):
        i,j,dx,dy=pairs(d,s,900); r=np.hypot(dx,dy); b=[0,30,60,120,200,300,450,600,900]; o=[]
        for n,(u,v) in (('NS',(dx,dy)),('OW',(dy,dx)),('schräg',((dx+dy)/2**.5,(dx-dy)/2**.5))): o.append((n,np.histogram(r[abs(u)<4],b)[0].tolist()))
        print(lo,hi,len(s),nm,'Maskenradius',round(rm(max(s.phot_rp_mean_mag.median(),4))),o)
S=X[X.eff]; s=Ga[Ga.phot_g_mean_mag<13]; i,j,dx,dy=pairs(S,s,900); r=np.hypot(dx,dy); g=s.phot_g_mean_mag.values[j]; L=np.select([g<8,g<10,g<12],[900,600,200],100)
c=((abs(dx)<4)|(abs(dy)<4))&(r<L); u,v=(dx+dy)/2**.5,(dx-dy)/2**.5; c1=((abs(u)<4)|(abs(v)<4))&(r<L); print('Überlebende auf erweitertem Kreuz',len(np.unique(i[c])),'gedreht',len(np.unique(i[c1])),len(S))
# Klumpigkeit der übrigen: naher Nachbar unter Überlebenden, Ausrichtung
O=S.drop(S.index[np.unique(i[c])]); t=cKDTree(xyz(O.ra.values,O.dec.values)); q,_=t.query(xyz(O.ra.values,O.dec.values),k=3,workers=4); q*=206265; print('übrige',len(O),'nächster Nachbar <30":',(q[:,1]<30).mean().round(3),'<60"',(q[:,1]<60).mean().round(3))
R=D[D.eff].sample(len(O),random_state=3); q=cKDTree(xyz(R.ra.values,R.dec.values)).query(xyz(R.ra.values,R.dec.values),k=2,workers=4)[0]*206265; print('Zufall gleicher Zahl <30"',(q[:,1]<30).mean().round(4),(q[:,1]<60).mean().round(4))
P=t.query_pairs(2*np.sin(np.radians(60/3600)/2),output_type='ndarray'); a,b=O.iloc[P[:,0]],O.iloc[P[:,1]]; dx=((a.ra.values-b.ra.values+180)%360-180)*np.cos(np.radians(a.dec.values)); dy=a.dec.values-b.dec.values; print('Paarrichtung (0=N-S, 90=O-W), je 15°:',np.histogram(np.degrees(np.arctan2(dx,dy))%180,np.arange(-7.5,188,15))[0]); print('Felder: Anteil je Grad Dekl.',O.dec.round(-1).value_counts().head().to_dict(),'r/VIS-Median',O.rv.median(),'|r/VIS 2-3',((O.rv<3).mean()).round(3))
ti=(O.ra.floordiv(1/np.cos(np.radians(65)))*1000+O.dec.floordiv(1)).value_counts(); print('oberste 10 % der Felder tragen',(ti.head(len(ti)//10).sum()/len(O)).round(3))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D Ga L T b dec dx dy e f g h hi i j k lo m n nm q r s u w x xyz", back=0)

# ── cell 11 · succeeded ────────────────────────────────────────────
import os,numpy as np,pandas as pd
from scipy.spatial import cKDTree
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
D=pd.read_parquet(C+'/w9/nord.parquet',columns=['ra','dec','vis','rv','eff']).reset_index(drop=True); Ga=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec'])
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
T=cKDTree(xyz(D.ra.values,D.dec.values)); out={}
rb=lambda g:.06158*g**4-1.98886*g**3+23.65131*g**2-123.78714*g+245.65947
print('Formel Streifen (Bogenminuten?)',{g:round(rb(g),2) for g in (4,5,6,7,8,9,10,10.3)})
for lo,hi in ((6,7),(7,8),(8,9),(9,10),(10,11)):
    s=Ga[Ga.phot_g_mean_mag.between(lo,hi)]; s=s.sample(min(len(s),2500),random_state=0)
    L=T.query_ball_point(xyz(s.ra.values,s.dec.values),2*np.sin(np.radians(850/3600)/2),workers=4); j=np.repeat(np.arange(len(s)),[len(l) for l in L]); i=np.concatenate([np.asarray(l,int) for l in L if l])
    dx=((D.ra.values[i]-s.ra.values[j]+180)%360-180)*3600*np.cos(np.radians(s.dec.values[j])); dy=(D.dec.values[i]-s.dec.values[j])*3600; e=D.eff.values[i]; rv=D.rv.values[i]
    b=np.array([0,30,60,90,120,150,200,250,300,400,500,600]); r=np.hypot(dx,dy); print(lo,hi,'Sterne',len(s),'RP Median',s.phot_rp_mean_mag.median().round(2))
    for nm,u in (('NS',dx),('OW',dy),('schräg',(dx+dy)/2**.5)):
        q=abs(u)<10; n=np.histogram(r[q],b)[0]; m=np.histogram(r[q&~e],b)[0]; f=np.histogram(r[q&(rv>2)],b)[0]; g=np.histogram(r[q&(rv>2)&e],b)[0]; print('  ',nm,'ausgeblendet',np.round(m/np.maximum(n,1),2).tolist(),'| r/VIS>2:',f.tolist(),'davon sichtbar',g.tolist())
    k=(abs(dx)<600)&(abs(dy)<600); h=np.arange(-600,601,8); out[f'n{lo}']=np.histogram2d(dy[k],-dx[k],[h,h])[0]; out[f'm{lo}']=np.histogram2d(dy[k&~e],-dx[k&~e],[h,h])[0]; w=k&(rv>2); out[f'x{lo}']=np.stack([-dx[w],dy[w],e[w]])
np.savez(C+'/w9/karte.npz',**out)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="A C N P R S T V X a b c d e ex f g h i j k m md n o out p ps q r rb s v w x", back=0)

# ── cell 12 · succeeded ────────────────────────────────────────────
import os,re,urllib.parse
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); exec(open(C+'/w9/scan9.py').read()); from astropy_healpix import HEALPix; from astropy.io import fits; from astropy.wcs import WCS; import astropy.units as U, warnings; warnings.simplefilter('ignore')
V=pd.read_parquet(C+'/w9/auswahl.parquet'); q=np.load(C+'/w9/psart.npz'); bad=np.unique(q['p'][q['w']==0]); good=np.unique(q['p'][q['w']==1])
h=HEALPix(16384,order='nested'); px=h.lonlat_to_healpix(V.ra.values*U.deg,V.dec.values*U.deg); V['ps']=np.isin(px,bad); V['pk']=V.ps|np.isin(px,good)
print('i-Störkarte markiert (Gewicht 0):',V.groupby('gr').ps.mean().round(3).to_dict(),'von Karte erfasst',V.groupby('gr').pk.mean().round(3).to_dict(),'nach Maske',V[V.eff].groupby('gr').ps.mean().round(3).to_dict(),'i/VIS>3,5 markiert',V.ps[V.iv>3.5].mean().round(3))
X=V[V.gr=='X']; N=V[V.gr=='N']; rs=20261225; A=X.sample(40,random_state=rs); S=X[X.eff&~X.object_id.isin(A.object_id)].sample(40,random_state=rs+1); o=N.sort_values('vis').reset_index(drop=True); k=np.searchsorted(o.vis.values,A.vis.values).clip(0,len(o)-1); K=o.iloc[k]
P=pd.concat([A.assign(g='A'),K.assign(g='K'),S.assign(g='S')]).sample(frac=1,random_state=rs+2).reset_index(drop=True); P.to_pickle(C+'/w9/schluessel.pkl')
def cut(i,d,pat,n=150):
    T=int(P.tileid[i]); x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=dr1/MER/{T}/{d}/',timeout=60).read().decode(); ks=[q for q in re.findall(r'<Key>([^<]*)</Key>',x) if re.search(pat,q) and q.endswith(('.fits','.fits.gz'))]
    if not ks: return None,x[:0]
    k=urllib.parse.quote(ks[-1]); b=get(k,0,57600); j=0
    while not re.search(rb'(^|.{80})*?END {77}',b[j:j+2880]) and j<54720: j+=2880
    H=fits.Header.fromstring(b[:j+2880].decode('ascii')); o=j+2880; x0,y0=[int(round(float(v))) for v in WCS(H).wcs_world2pix(P.ra[i],P.dec[i],0)]; nx,ny=H['NAXIS1'],H['NAXIS2']; out=np.full((2*n+1,2*n+1),np.nan); a,e=max(0,y0-n),min(ny,y0+n+1); d=np.frombuffer(get(k,o+a*nx*4,o+e*nx*4),'>f4').reshape(e-a,nx); xa,xe=max(0,x0-n),min(nx,x0+n+1); out[a-y0+n:e-y0+n,xa-x0+n:xe-x0+n]=d[:,xa:xe]; return out,ks[-1]
try:
    r=cut(0,'MEGACAM','BGSUB-MOSAIC-CFIS-R'); print(r[1][-90:],None if r[0] is None else r[0].shape)
except Exception as e: print(repr(e))
x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=dr1/MER/{int(P.tileid[0])}/&delimiter=/',timeout=60).read().decode(); print(re.findall(r'<Prefix>([^<]*)',x)); x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=dr1/MER/{int(P.tileid[0])}/MEGACAM/',timeout=60).read().decode(); print(re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)',x))
J=[(i,d,p) for i in range(len(P)) for d,p in (('MEGACAM','BGSUB-MOSAIC-CFIS-R'),('VIS','BGSUB-MOSAIC-VIS'))]
with ThreadPoolExecutor(24) as ex: R=list(ex.map(lambda a:cut(*a)[0],J))
pd.to_pickle({(a[0],a[1]):r for a,r in zip(J,R)},C+'/w9/bilder9.pkl'); print('fehlend',sum(r is None for r in R))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
I={(a[0],a[1]):r for a,r in zip(J,R)}
for pg in range(3):
    fig,ax=plt.subplots(5,16,figsize=(20,6.9))
    for m in range(40):
        i=pg*40+m
        for c,d in enumerate(('MEGACAM','VIS')):
            a=ax[m//8,2*(m%8)+c]; a.set_xticks([]); a.set_yticks([]); im=I[(i,d)]
            if im is None: continue
            md=np.nanmedian(im); s=1.48*np.nanmedian(abs(im-md))+1e-12; a.imshow(np.arcsinh((im-md)/s/3),origin='lower',cmap='gray_r',vmin=-.6,vmax=3,interpolation='antialiased'); a.add_patch(plt.Circle((150,150),16,fill=False,ec='r',lw=.9)); a.set_title(f'{i} r' if c==0 else 'VIS',fontsize=8,pad=1)
    fig.subplots_adjust(.002,.002,.998,.975,.02,.13); fig.savefig(f'{C}/w9/blind{pg}.png',dpi=78); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C P d f g i m p s t v w", back=0)

# ── cell 13 · succeeded ────────────────────────────────────────────
import os,subprocess,sys,time
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
g=open(C+'/w9/gaia9.py').read().replace('if d>10]; ra,de=ra[de>10],de[de>10]','if d<10]; ra,de=ra[de<10],de[de<10]').replace("/w9/gaia_{part}","/w9/sgaia_{part}").replace('phot_g_mean_mag<13]','phot_g_mean_mag<11]').replace('.min>13','.min>11'); open(C+'/w9/sgaia9.py','w').write(g)
m=open(C+'/w9/mask9.py').read().replace('deg<10: return None','deg>10: return None').replace("[part%4::4]","[part%4::8]").replace("/w9/mask_{v}","/w9/smask_{v}"); open(C+'/w9/smask9.py','w').write(m)
t=time.time(); P=[subprocess.Popen([sys.executable,f'{C}/w9/{s}.py',C,str(i)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True) for s in ('smask9','sgaia9') for i in range(4)]
for p in P: print(p.communicate()[0][-400:],p.returncode,round(time.time()-t),flush=True)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D Ga L X a b d dec dx dy e f g hi i j lo m nm p q r s w xyz", back=0)

# ── cell 14 · succeeded ────────────────────────────────────────────
import os,glob,numpy as np,pandas as pd,pyarrow.parquet as pq
from scipy.spatial import cKDTree
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); Ga=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec'])
D=pd.concat([pq.read_table(f,columns=['object_id','ra','dec','vis','r','g','i']).to_pandas() for f in sorted(glob.glob(C+'/w9/p*_N.parquet'))]); D=D[D.vis>.912].drop_duplicates('object_id')
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
def arms(d,lo,hi,a,b,w=10):
    s=Ga[Ga.phot_g_mean_mag.between(lo,hi)]; L=cKDTree(xyz(s.ra.values,s.dec.values)).query_ball_point(xyz(d.ra.values,d.dec.values),2*np.sin(np.radians(b/3600)/2),workers=4); i=np.repeat(np.arange(len(d)),[len(l) for l in L]); j=np.array([q for l in L for q in l],int); dx=((d.ra.values[i]-s.ra.values[j]+180)%360-180)*3600*np.cos(np.radians(s.dec.values[j])); dy=(d.dec.values[i]-s.dec.values[j])*3600; m=np.hypot(dx,dy)>a; return int((m&(abs(dx)<w)).sum()),int((m&(abs(dy)<w)).sum()),int((m&(abs(dx+dy)/2**.5<w)).sum()),int((m&(abs(dx-dy)/2**.5<w)).sum())
for b in 'rgi':
    q=D[b]/D.vis; hi=q.quantile(.99); 
    for nm,th in (('>99-%-Quantil',hi),('>2x99-%',2*hi if hi>0 else 2)): X=D[q>th]; print(b,nm,round(float(th),2),len(X),'Arme NS, OW, schräg, schräg | G6-8 150-300":',arms(X,6,8,150,300),'G8-9 120-200":',arms(X,8,9,120,200),'G9-10 60-120":',arms(X,9,10,60,120),flush=True)
print('alle Galaxien (jede 20.)',arms(D.iloc[::20],8,9,120,200))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C K P g i k rv s u v w", back=0)

# ── cell 15 · succeeded ────────────────────────────────────────────
import os,json,hashlib,datetime,pandas as pd
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
ja={'gerade':[2,10,13,15,17,21,23,26,27,31,35,36,41,44,46,50,52,53,54,58,59,62,67,68,74,83,85,88,89,93,94,95,97,98,105,107,108,115,117,118],'schräg':[18,19,28,42,63,73,75,114],'Hof':[0,25,100,113],'sonstiges':[1,80]}
u={i:k for k,v in ja.items() for i in v}; s=json.dumps({i:u.get(i,'nein') for i in range(120)},ensure_ascii=False); open(C+'/w9/urteil.json','w').write(s); print('Urteil gesichert',datetime.datetime.utcnow(),hashlib.sha256(s.encode()).hexdigest()[:16],len(u))
P=pd.read_pickle(C+'/w9/schluessel.pkl'); P['urteil']=[u.get(i,'nein') for i in range(120)]; print(pd.crosstab(P.g,P.urteil)); P['ja']=P.urteil!='nein'; print(P.groupby('g').ja.agg(['sum','count']))
print(P[(P.g!='K')&~P.ja][['g','rv','vis','iv','z','det_quality_flag','spurious_flag','eff']].round(2).to_string()); print('K ja:',P[(P.g=='K')&P.ja][['rv','urteil']])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D G L N O R S W X a b d dec dx dy e f g h hi i j k lo m n nm o p pr px q r rb rv s t u v w x xyz", back=0)

# ── cell 16 · succeeded ────────────────────────────────────────────
import os,glob,numpy as np,pandas as pd,pyarrow.parquet as pq,astropy.units as U
from scipy.spatial import cKDTree; from astropy_healpix import HEALPix
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
def pr(d,s,R):
    L=cKDTree(xyz(s.ra.values,s.dec.values)).query_ball_point(xyz(d.ra.values,d.dec.values),2*np.sin(np.radians(R/3600)/2),workers=4); i=np.repeat(np.arange(len(d)),[len(l) for l in L]); j=np.array([q for l in L for q in l],int); return i,j,((d.ra.values[i]-s.ra.values[j]+180)%360-180)*3600*np.cos(np.radians(s.dec.values[j])),(d.dec.values[i]-s.dec.values[j])*3600
rb=lambda g:60*(.06158*g**4-1.98886*g**3+23.65131*g**2-123.78714*g+245.65947)
# G3 Norden
D=pd.read_parquet(C+'/w9/nord.parquet',columns=['object_id','ra','dec','vis','rv','eff']); D=D[D.vis>.912]; G=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec']); s=G[G.phot_rp_mean_mag<10.3]
X=D[(D.rv>2)&D.eff]; N=D[D.eff].iloc[::25]
def rot(d,w=14.64,f=1.):
    i,j,dx,dy=pr(d,s,1100); l=np.maximum(rb(np.maximum(s.phot_rp_mean_mag.values[j],4)),0)*f; k=(abs(dx)<w)&(abs(dy)<l); arm=(abs(dx)<10)&(abs(dy)<600)&(abs(dy)>30); q=(abs(dy)<10)&(abs(dx)<600)&(abs(dx)>30); return len(d),len(np.unique(i[k])),len(np.unique(i[arm])),len(np.unique(i[k&arm])),len(np.unique(i[q]))
for f in (1,1.5,2,3):
    a=rot(X,f=f); b=rot(N,f=f); print('Streifen N-S, Länge x',f,'| Überlebende r/VIS>2: n,entfernt,auf N-S-Arm,davon entfernt,O-W-Arm',a,'Anteil Arm',round(a[3]/a[2],3),'| übrige Galaxien entfernt',b[1],b[0],round(b[1]/b[0],5))
# Verteilung g/VIS (Streifen in HSC?) entfällt; G2 Süden
Gs=pd.concat([pd.read_parquet(f) for f in glob.glob(C+'/w9/sgaia_*.parquet')]).drop_duplicates(['ra','dec']); S=pd.concat([pq.read_table(f,columns=['ra','dec','vis','r']).to_pandas() for f in sorted(glob.glob(C+'/w9/p*_S.parquet'))]).drop_duplicates(['ra','dec']); S['rv']=S.r/S.vis; print('Süd',len(S),(S.rv>2).sum(),len(Gs))
px=[];wt=[]
for i in range(4): z=np.load(f'{C}/w9/smask_WL_{i}.npz'); px.append(z['pix']); wt.append(z['wt'])
px=np.concatenate(px); wt=np.concatenate(wt); o=np.argsort(px,kind='stable'); px,wt=px[o],wt[o]; h=HEALPix(16384,order='nested')
b=np.array([0,30,60,90,120,150,200,250,300,400,500,600])
for lo,hi in ((6,7),(7,8),(8,9),(9,10)):
    t=Gs[Gs.phot_g_mean_mag.between(lo,hi)]
    for nm,d in (('r/VIS>2',S[S.rv>2]),('normal',S[(S.rv<1.2)])):
        i,j,dx,dy=pr(d,t,600); r=np.hypot(dx,dy); m=(abs(dx)<10)|(abs(dy)<10)|(abs(dx+dy)<14.14); i,dx,dy,r=i[m],dx[m],dy[m],r[m]; p=h.lonlat_to_healpix(d.ra.values[i]*U.deg,d.dec.values[i]*U.deg); k=np.searchsorted(px,p); k[k==len(px)]=0; kn=px[k]==p; w=np.where(kn,wt[k],np.nan)
        for a,u in (('NS',dx),('OW',dy),('schräg',(dx+dy)/2**.5)): q=abs(u)<10; n=np.histogram(r[q],b)[0]; qk=q&kn; n2=np.histogram(r[qk],b)[0]; v=np.histogram(r[qk],b,weights=1-w[qk])[0]; print('Süd',lo,hi,nm,a,'n',n.tolist(),'ausgeblendet',np.round(v/np.maximum(n2,1),2).tolist())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D G K L V dec dx e j n q r rv s t xyz", back=0)

# ── cell 17 · succeeded ────────────────────────────────────────────
import os,numpy as np,pandas as pd
from scipy.spatial import cKDTree
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
D=pd.read_parquet(C+'/w9/nord.parquet',columns=['ra','dec','rv','eff']); D=D[(D.rv>2)&D.eff]; G=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec']); s=G[G.phot_g_mean_mag.between(7.5,9)].reset_index(drop=True)
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
L=cKDTree(xyz(D.ra.values,D.dec.values)).query_ball_point(xyz(s.ra.values,s.dec.values),2*np.sin(np.radians(230/3600)/2))
n=[]
for j,l in enumerate(L):
    dx=(D.ra.values[l]-s.ra[j])*3600*np.cos(np.radians(s.dec[j])); n.append((abs(dx)<10).sum())
s['n']=n; print(s.n.describe(),(s.n>=1).mean()); t=s.sort_values('n',ascending=False).head(12); print(t[['ra','dec','phot_g_mean_mag','phot_rp_mean_mag','n']])
V=pd.read_parquet(C+'/w9/auswahl.parquet',columns=['ra','dec','tileid','gr']); K=cKDTree(xyz(V.ra.values,V.dec.values))
for j in t.index: q=K.query_ball_point(xyz(s.ra.values[[j]],s.dec.values[[j]])[0],np.radians(250/3600)); print(j,V.tileid.iloc[q].value_counts().to_dict())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D G L M N O R S T V W X a b c cut d dec dx dy e ex f g h i im j k l n nm o out p q r range rb rv s u v w wt x xyz z", back=0)

# ── cell 18 · succeeded ────────────────────────────────────────────
import os,re,glob,urllib.parse,warnings; warnings.simplefilter('ignore')
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); exec(open(C+'/w9/scan9.py').read()); from astropy_healpix import HEALPix; from astropy.io import fits; from astropy.wcs import WCS; import astropy.units as U; from scipy.spatial import cKDTree
h=HEALPix(16384,order='nested')
def maske(vor):
    z=[np.load(f'{C}/w9/{vor}_WL_{i}.npz') for i in range(4)]; p=np.concatenate([q['pix'] for q in z]); w=np.concatenate([q['wt'] for q in z]); o=np.argsort(p,kind='stable'); return p[o],w[o]
def wert(M,ra,de):
    q=h.lonlat_to_healpix(ra*U.deg,de*U.deg); k=np.searchsorted(M[0],q); k[k==len(M[0])]=0; return np.where(M[0][k]==q,M[1][k],np.nan)
MN=maske('mask'); MS=maske('smask'); print('Gewichte Nord',np.nanpercentile(MN[1],[0,5,20,25,50,100]),'Süd',np.nanpercentile(MS[1],[0,5,20,25,50,100]))
# gestapelte Karte: Sterne G 8-9
GN=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec']); GS=pd.concat([pd.read_parquet(f) for f in glob.glob(C+'/w9/sgaia_*.parquet')]).drop_duplicates(['ra','dec'])
XN=pd.read_parquet(C+'/w9/nord.parquet',columns=['ra','dec','vis','rv']); XN=XN[(XN.vis>.912)&(XN.rv>2)]; S=pd.concat([pq.read_table(f,columns=['ra','dec','vis','r']).to_pandas() for f in sorted(glob.glob(C+'/w9/p*_S.parquet'))]).drop_duplicates(['ra','dec']); XS=S[S.r/S.vis>2]
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
g=np.arange(-296,297,8.); gx,gy=np.meshgrid(g,g); out={}
for nm,G,M,X in (('N',GN,MN,XN),('S',GS,MS,XS)):
    s=G[G.phot_g_mean_mag.between(8,9)].reset_index(drop=True); m0=wert(M,s.ra.values,s.dec.values); s=s[~np.isnan(m0)].reset_index(drop=True); s=s.sample(min(len(s),2000),random_state=0).reset_index(drop=True); a=np.zeros_like(gx); n=np.zeros_like(gx)
    for r,d in zip(s.ra.values,s.dec.values):
        w=wert(M,(r+gx.ravel()/3600/np.cos(np.radians(d)))%360,d+gy.ravel()/3600).reshape(gx.shape); k=~np.isnan(w); a+=np.where(k,1-w,0); n+=k
    L=cKDTree(xyz(X.ra.values,X.dec.values)).query_ball_point(xyz(s.ra.values,s.dec.values),2*np.sin(np.radians(430/3600)/2)); j=np.repeat(np.arange(len(s)),[len(l) for l in L]); i=np.concatenate([np.asarray(l,int) for l in L if l]); dx=((X.ra.values[i]-s.ra.values[j]+180)%360-180)*3600*np.cos(np.radians(s.dec.values[j])); dy=(X.dec.values[i]-s.dec.values[j])*3600
    out['f'+nm]=a/np.maximum(n,1); out['d'+nm]=np.stack([dx,dy]); c=len(g)//2; print(nm,'Sterne',len(s),'erfasst',(n.mean()/len(s)).round(3),'Rand',out['f'+nm][0].mean().round(3),'ausgeblendet bei 136": O',out['f'+nm][c,c+17].round(3),'W',out['f'+nm][c,c-17].round(3),'N',out['f'+nm][c+17,c].round(3),'S',out['f'+nm][c-17,c].round(3)); q=(np.hypot(dx,dy)>120)&(np.hypot(dx,dy)<200); print('  Ausreißer 120-200": N-S',(q&(abs(dx)<10)).sum(),'O-W',(q&(abs(dy)<10)).sum())
# Beispielstern
ra0,de0,T=205.342298,74.485313,102163373; n=2700
def cut(d,pat):
    x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=dr1/MER/{T}/{d}/',timeout=60).read().decode(); k=urllib.parse.quote([q for q in re.findall(r'<Key>([^<]*)</Key>',x) if re.search(pat,q) and q.endswith('.fits')][-1]); b=get(k,0,57600); j=0
    while not re.search(rb'(^|.{80})*?END {77}',b[j:j+2880]): j+=2880
    H=fits.Header.fromstring(b[:j+2880].decode('ascii')); o=j+2880; W=WCS(H); x0,y0=[int(round(float(v))) for v in W.wcs_world2pix(ra0,de0,0)]; nx,ny=H['NAXIS1'],H['NAXIS2']; a,e=max(0,y0-n),min(ny,y0+n); out=np.full((2*n,2*n),np.nan,'f4'); st=np.linspace(a,e,17).astype(int)
    with ThreadPoolExecutor(16) as ex: Z=list(ex.map(lambda q:np.frombuffer(get(k,o+q[0]*nx*4,o+q[1]*nx*4),'>f4').reshape(-1,nx)[:,max(0,x0-n):min(nx,x0+n)],zip(st[:-1],st[1:])))
    z=np.concatenate(Z); u=max(0,x0-n)-x0+n; out[a-y0+n:e-y0+n,u:u+z.shape[1]]=z; return out,W,x0,y0
R=cut('MEGACAM','BGSUB-MOSAIC-CFIS-R'); V=cut('VIS','BGSUB-MOSAIC-VIS'); p5=lambda im:np.nanmean(im.reshape(n//3,6,n//3,6) if 0 else im.reshape(2*n//6,6,2*n//6,6),axis=(1,3)); out['r']=p5(R[0]); out['v']=p5(V[0]); yy,xx=np.mgrid[0:2*n:6,0:2*n:6]+2.5; sk=R[1].wcs_pix2world(xx.ravel()+R[2]-n,yy.ravel()+R[3]-n,0); out['mk']=wert(MN,sk[0],sk[1]).reshape(xx.shape)
D=pd.read_parquet(C+'/w9/nord.parquet',columns=['ra','dec','vis','rv','eff','z']); D=D[(D.vis>.912)&(abs(D.dec-de0)<.08)&(abs(D.ra-ra0)*np.cos(np.radians(de0))<.08)].copy(); u,v=R[1].wcs_world2pix(D.ra.values,D.dec.values,0); D['x']=(u-R[2])*.1; D['y']=(v-R[3])*.1; D.to_parquet(C+'/w9/beispiel.parquet'); np.savez(C+'/w9/abb.npz',**out)
q=D[(D.rv>2)]; print('Beispiel: Galaxien',len(D),'r/VIS>2',len(q),'davon sichtbar',q.eff.sum(),'fehlende Bildanteile',np.isnan(out['r']).mean().round(3)); up=R[1].wcs_world2pix(ra0,de0+.01,0); print('Norden im Bild (dx,dy):',np.round([up[0]-R[2],up[1]-R[3]],0))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D E L O a ax d dx dy e f fig im k ls m md o q r rb s t v", back=0)

# ── cell 19 · succeeded ────────────────────────────────────────────
import os,numpy as np,pandas as pd
try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.lines import Line2D; from matplotlib.patches import Patch
apply_figure_style(sizes=(12,11,10)); C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); O=np.load(C+'/w9/abb.npz'); D=pd.read_parquet(C+'/w9/beispiel.parquet'); os.makedirs('dr1r',exist_ok=True)
def bild(a,im,e):
    md=np.nanmedian(im); s=1.48*np.nanmedian(abs(im-md)); a.imshow(np.arcsinh((im-md)/s/3),origin='lower',cmap='gray_r',vmin=-.5,vmax=3.2,extent=e,interpolation='antialiased')
E=[-270,270,-270,270]
fig,ax=plt.subplots(1,3,figsize=(11,4.7),layout='constrained')
bild(ax[0],O['v'],E); bild(ax[1],O['r'],E); bild(ax[2],O['r'],E)
m=np.where(np.nan_to_num(O['mk'])<.5,1.,np.nan); ax[2].imshow(m,origin='lower',extent=E,cmap=matplotlib.colors.ListedColormap(['#3B78C2']),alpha=.45)
q=D[(D.rv>2)&D.eff]; ax[2].scatter(q.x,q.y,s=26,marker='o',facecolors='none',edgecolors='#D55E00',linewidths=1.3)
for a,t in zip(ax,('Weltraumbild (VIS)','Rotes Bodenbild (Hawaii)','Dasselbe mit amtlicher Maske')):
    a.set_title(t); a.set(xlim=(-262,262),ylim=(-262,262),xticks=[],yticks=[]); set_frame(a,'boxed')
ax[0].plot([-240,-180],[-240,-240],color='k',lw=2.5); ax[0].text(-168,-240,'1 Bogenminute',va='center',bbox=dict(fc='white',ec='none',pad=1.5,alpha=.85))
ax[0].annotate('',xy=(-235,245),xytext=(-235,175),arrowprops=dict(arrowstyle='->',lw=1.6)); ax[0].text(-222,228,'Norden',va='center',bbox=dict(fc='white',ec='none',pad=1,alpha=.7))
fig.legend(handles=[Patch(fc='#3B78C2',alpha=.45,label='von der Maske ausgeblendet'),Line2D([],[],marker='o',ls='',mfc='none',mec='#D55E00',mew=1.3,label='Galaxie bleibt drin, obwohl ihr r-Wert verdorben ist (r/VIS über 2)')],loc='outside lower center',ncols=2)
# Shows: Ein heller Stern im Nordfeld: drei Aufnahmen desselben Ausschnitts, Weltraumbild, rotes Bodenbild, Bodenbild mit Maske. Der Lichtstreifen läuft nord-südlich, der Maskenstreifen ost-westlich.
# Methods:
# 1. Stern bei RA 205,342°, Dec 74,485° (Gaia G 7,9), gewählt als einer der stärksten Fälle, nicht als typischer.
# 2. Ausschnitte aus den öffentlichen DR1-Mosaiken VIS und CFIS-r, auf 0,6 Bogensekunden je Bildpunkt gemittelt, Helligkeit gestaucht (arcsinh).
# 3. Blau: Kartenpunkte der amtlichen Gesamtmaske (WL) mit Gewicht unter 0,5 oder ohne Eintrag.
# 4. Kreise: Galaxien heller als 24 mag, von der Maske behalten, mit r/VIS über 2.
fig.savefig('dr1r/streifen_aufnahme.png',dpi=250); check_figure(fig,'dr1r/streifen_aufnahme.png',final_width_in=11,min_pt=8); plt.close(fig)
fig,ax=plt.subplots(1,2,figsize=(9.6,5.2),layout='constrained',sharey=True); L=300
for a,k,t in zip(ax,'NS',('Nordfeld: Maske liegt quer','Südfeld: Maske passt')):
    im=a.imshow(100*O['f'+k],origin='lower',extent=[-L,L,-L,L],cmap='Blues',vmin=0,vmax=100); dx,dy=O['d'+k]; q=np.hypot(dx,dy)>60; r=np.random.default_rng(0).permutation(np.flatnonzero(q&(abs(dx)<L)&(abs(dy)<L)))[:6000]
    a.scatter(dx[r],dy[r],s=1.6,color='#D55E00',lw=0,rasterized=True); a.set_title(t); a.set(xlim=(-L,L),ylim=(-L,L),xlabel='West – Ost (Bogensekunden)',xticks=[-300,-150,0,150,300],yticks=[-300,-150,0,150,300]); set_frame(a,'boxed')
ax[0].set_ylabel('Süd – Nord (Bogensekunden)'); fig.colorbar(im,ax=ax,shrink=.75,label='Von der Maske ausgeblendet (%)')
fig.legend(handles=[Line2D([],[],marker='o',ls='',color='#D55E00',ms=4,label='Galaxie mit verdorbenem r-Wert (r/VIS über 2)')],loc='outside lower center')
# Shows: Amtliche Maske um Sterne der Helligkeit 8 bis 9, Nord und Süd: Flächenkarten mit Punkten. Der Maskenstreifen liegt beide Male ost-westlich, die verdorbenen r-Werte im Norden nord-südlich, im Süden ost-westlich.
# Methods:
# 1. Maskengewicht um 1081 Sterne im Norden und 1646 im Süden (Gaia G 8 bis 9) übereinandergelegt, Raster 8 Bogensekunden.
# 2. Punkte: Galaxien heller als 24 mag mit r/VIS über 2 um dieselben Sterne, ab 60 Bogensekunden Abstand, zufällig höchstens 6000 gezeigt.
# 3. Die Karte des Südens beruht auf der Hälfte der Maskendateien.
fig.savefig('dr1r/maske_quer.png',dpi=250); check_figure(fig,'dr1r/maske_quer.png',final_width_in=9.6,min_pt=8); plt.close(fig)

