#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 01:18 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · succeeded ─────────────────────────────────────────────
import sys, importlib, os, subprocess
for m in ['numpy','pandas','scipy','matplotlib','astropy','s3fs','fsspec','pyarrow','duckdb','requests']:
    try:
        k=importlib.import_module(m); print(m, getattr(k,'__version__','?'))
    except Exception as e: print(m,'FEHLT',type(e).__name__)
print(os.getcwd(), os.environ.get('CS_WORKDIR'))
print(os.path.exists('ergebnisse/messwerte'), os.cpu_count())
import urllib.request
try:
    r=urllib.request.urlopen('https://nasa-irsa-euclid-q1.s3.us-east-1.amazonaws.com/?list-type=2&delimiter=/&prefix=q1/',timeout=20); print(r.read()[:1500])
except Exception as e: print(repr(e)[:400])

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

# ── Python restarted. Earlier variables are gone ──
__variables__(keep=0, names="e k m r", back=0)

# ── cell 2 · succeeded ─────────────────────────────────────────────
import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
_helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-lit-review/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
_helper = pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found")
LITREV_DIR = str(_helper.parent)
exec(_helper.read_text())
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); os.makedirs(C,exist_ok=True)
try:
    p=arxiv_papers(ids=['2503.15306','2611.16444','2503.15322','2511.02926'])
    for x in p['papers']: print(x['id'],x['title'],x['published'][:10],x['journal_ref'],x['doi'])
    f=arxiv_pdf('2503.15306',folder=C); print(f)
except Exception as e: print(repr(e)[:500])

# ── cell 3 · succeeded ─────────────────────────────────────────────
import os, io, re, time, urllib.request, urllib.parse, numpy as np, pandas as pd, pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); U='eingaben/'; B='nasa-irsa-euclid-q1'
def get(url,rng=None):
    for t in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(url,headers={'Range':rng} if rng else {}),timeout=40).read()
        except Exception:
            if t==4: raise
            time.sleep(1+t)
def ls(b,pre):
    out=[];tok=''
    while True:
        x=get(f'https://{b}.s3.amazonaws.com/?list-type=2&prefix={pre}'+(f'&continuation-token={urllib.parse.quote(tok)}' if tok else '')).decode()
        out+=[(b,k,int(s)) for k,s in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)]
        m=re.search(r'<NextContinuationToken>([^<]*)',x)
        if not m: return out
        tok=m.group(1)
class RF(io.RawIOBase):
    def __init__(s,u,n): s.u,s.n,s.p,s.c=u,n,0,[]
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def tell(s): return s.p
    def load(s,a,b): s.c.append((a,b,get(s.u,f'bytes={a}-{b-1}')))
    def readinto(s,b):
        n=min(len(b),s.n-s.p)
        if n<=0: return 0
        for a,e,d in s.c:
            if a<=s.p and s.p+n<=e: x=d[s.p-a:s.p-a+n]; break
        else: x=get(s.u,f'bytes={s.p}-{s.p+n-1}')
        b[:len(x)]=x; s.p+=len(x); return len(x)
H=[x for x in ls(B,'contributed/q1/merged_objects/hats/euclid_q1_merged_objects-hats/dataset/') if 'Npix' in x[1]]
bp=lambda k:(lambda m:int(m[2])//4**int(m[1]))(re.search(r'Norder=(\d+)/.*Npix=(\d+)',k))
from collections import Counter
print(len(H),Counter(bp(x[1]) for x in H),sum(x[2] for x in H)/1e9)
b,k,n=[x for x in H if bp(x[1])==2][0]; f=pq.ParquetFile(RF(f'https://{b}.s3.amazonaws.com/{k}',n)); nm=f.schema_arrow.names
print(k,n,len(nm),f.metadata.num_row_groups,f.metadata.num_rows)
print([c for c in nm if c.startswith('phz')][:120]); print([c for c in nm if re.search('flux.*(templfit|2fwhm|aper|total|psf)',c)][:120]); print([c for c in nm if re.search('flag|tile|spurious|ebv|gal_',c)][:80])
E=pd.read_csv(U+'Experiment-5.6/data/EXP-003',skipinitialspace=True); print(E.shape)

# ── cell 4 · succeeded ─────────────────────────────────────────────
c_f=[c for c in nm if re.match(r'phz_flux(err)?_(u_ext_megacam|g_ext_hsc|r_ext_megacam|i_ext_panstarrs|z_ext_hsc|[ugriz]_ext_decam|vis|y|j|h)_unif',c)]
cols=['object_id','ra','dec','tileid','phz_phz_median','phz_phz_mode_1','phz_phz_mode_1_area','phz_phz_mode_2','phz_phz_mode_2_area','phz_phz_classification','phz_phz_flags','phz_best_chi2','phz_photometric_system','mer_spurious_flag','mer_det_quality_flag','mer_point_like_prob','mer_gal_ebv']+c_f+[c for c in nm if re.match(r'mer_flag_(vis|y|j|h|u_ext_megacam|g_ext_hsc|r_ext_megacam|i_ext_panstarrs|z_ext_hsc|[griz]_ext_decam)$',c)]
cols=[c for c in dict.fromkeys(cols) if c in nm]; print(len(cols))
def scan(a):
    b,k,n=a; fo=RF(f'https://{b}.s3.amazonaws.com/{k}',n); T=min(n,8_000_000); fo.load(n-T,n); f=pq.ParquetFile(fo,pre_buffer=False); md=f.metadata
    g0=md.row_group(0); ix={g0.column(j).path_in_schema:j for j in range(md.num_columns)}; out=[];cnt=np.zeros(1000,int)
    cc=[c for c in cols if c in ix]; miss=set(cols)-set(cc)
    for i in range(md.num_row_groups):
        g=md.row_group(i)
        r=[]
        for c in cc:
            q=g.column(ix[c]); o=min(q.dictionary_page_offset or q.data_page_offset,q.data_page_offset); r.append((o,o+q.total_compressed_size))
        r.sort(); m=[list(r[0])]
        for x,y in r[1:]:
            if x-m[-1][1]<300_000: m[-1][1]=max(y,m[-1][1])
            else: m.append([x,y])
        for x,y in m: fo.load(x,y)
        d=f.read_row_group(i,columns=cc,use_threads=False).to_pandas(); fo.c=fo.c[:1]
        out.append(d[(d.phz_phz_classification==2)&(d.phz_phz_flags==0)&(d.phz_flux_vis_unif>0.912)])
    return pd.concat(out),miss
t0=time.time(); x,m=scan([x for x in H if bp(x[1])==2][0]); print(len(x),m,round(time.time()-t0,1)); print(x.iloc[0].to_string())

# ── cell 5 · succeeded ─────────────────────────────────────────────
t0=time.time()
def sc(a):
    for t in range(3):
        try: return scan(a)[0]
        except Exception as e: er=repr(e)[:200]
    return er
R=[];bad=[]
for grp,nw in (([x for x in H if bp(x[1])in(2,3)],6),([x for x in H if bp(x[1])not in(2,3)],6)):
    with ThreadPoolExecutor(nw) as ex:
        for a,x in zip(grp,ex.map(sc,grp)):
            (bad.append((a[1],x)) if isinstance(x,str) else R.append(x))
    print(len(R),len(bad),round(time.time()-t0),flush=True)
A=pd.concat(R).drop_duplicates('object_id'); A.to_pickle(C+'/A.pkl'); print(len(A),bad[:3],A.memory_usage().sum()/1e9)
A['feld']=np.where(A.dec>0,'N',np.where(A.dec>-35,'F','S')); print(A.feld.value_counts().to_dict())
N=A[A.dec>0]; print('EXP-003 wiedergefunden',E.object_id.isin(N.object_id).sum(),'von',len(E),(N.phz_phz_median>3).sum())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=5, names="C LITREV_DIR _helper _helper_files _plugins f", back=0)

# ── cell 6 · succeeded ─────────────────────────────────────────────
import glob as _glob, os, pathlib, subprocess, re
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
_helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-lit-review/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
_helper = pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found")
LITREV_DIR = str(_helper.parent)
exec(_helper.read_text())
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
for i in ['2611.15987','2503.15305','2611.16444']:
    f=arxiv_pdf(i,folder=C); subprocess.run(['pdftotext',f,f[:-4]+'.txt'],stderr=subprocess.DEVNULL); print(f,os.path.getsize(f[:-4]+'.txt'))

# ── Back in the earlier Python, with its variables as cell 5 left them ──
__variables__(keep=0, names="A B C Counter E H LITREV_DIR N R RF ThreadPoolExecutor U _glob _helper _helper_files _plugins a b bad bp c_f cols e ex f get grp i io k ls m n nm np nw os p pathlib pd pq r re sc scan t0 time urllib x", back=5)

# ── cell 7 · succeeded ─────────────────────────────────────────────
BN=['u_ext_megacam','g_ext_hsc','r_ext_megacam','i_ext_panstarrs','z_ext_hsc','vis','y','j','h']; BS=['g_ext_decam','r_ext_decam','i_ext_decam','z_ext_decam','vis','y','j','h']
def grp(D,flag0=True):
    d=D[D.mer_spurious_flag==0] if flag0 else D; p=d.phz_phz_median.round(2)
    return d[p.between(3.6,3.69)],d[p.between(3.4,3.59)|p.between(3.7,3.89)]
def ueber(d):
    p=d.phz_phz_median.round(2); s=p.between(3.6,3.69).sum(); e=(p.between(3.4,3.59).sum()+p.between(3.7,3.89).sum())/4; return int(s),e,s/e if e else np.nan
N=A[A.dec>0]; F=A[A.dec.between(-35,0)]; Sd=A[A.dec<-35]
for n,d in (('Nord',N),('Fornax',F),('Süd',Sd)): print(n,len(d),'alle',ueber(d),'ohne Marke',ueber(d[d.mer_spurious_flag==0]))
print('Hist z 3-5 je 0.1 (ohne Marke)'); 
for n,d in (('Nord',N),('Fornax',F),('Süd',Sd)): print(n,np.histogram(d.phz_phz_median[d.mer_spurious_flag==0].round(2),np.arange(2.995,5.0,.1))[0].tolist())
S,K=grp(N); print('S',len(S),'K',len(K)); f=1-ueber(N[N.mer_spurious_flag==0])[1]/len(S); print('Anteil Überschuss in S',round(f,3))
ex=lambda s,k:(s-(1-f)*k)/f
print('System',S.phz_photometric_system.value_counts().to_dict(),K.phz_photometric_system.value_counts().to_dict())
print('--- B: fehlende Bänder (Fehler 0 oder NaN)')
mi=lambda d,b:~(d['phz_fluxerr_'+b+'_unif']>0)
for b in BN: print(f'{b:16s} S {mi(S,b).mean():.3f} K {mi(K,b).mean():.3f} alle Nord {mi(N[N.mer_spurious_flag==0],b).mean():.3f}  Überschuss {ex(mi(S,b).mean(),mi(K,b).mean()):.3f}')
anyS=np.any([mi(S,b) for b in BN],0).mean(); anyK=np.any([mi(K,b) for b in BN],0).mean(); print('mind. ein Band',anyS,anyK)
for b in BN:
    c='mer_flag_'+b
    if c in S: print(c,'≠0: S',round((S[c].fillna(-1)!=0).mean(),3),'K',round((K[c].fillna(-1)!=0).mean(),3))
print('--- A: u-Signal')
for n,d in (('S',S),('K',K)):
    ok=~mi(d,'u_ext_megacam'); q=d[ok]; sn=q.phz_flux_u_ext_megacam_unif/q.phz_fluxerr_u_ext_megacam_unif
    print(n,'mit u',ok.sum(),'u>3σ',round((sn>3).mean(),3),'Median u/g',round((q.phz_flux_u_ext_megacam_unif/q.phz_flux_g_ext_hsc_unif).median(),3),'Median S/N u',round(sn.median(),2))
print('chi2 Median S/K/alle',S.phz_best_chi2.median(),K.phz_best_chi2.median(),N.phz_best_chi2.median()); print('punktförmig',(S.mer_point_like_prob>.7).mean(),(K.mer_point_like_prob>.7).mean())
print('mag',23.9-2.5*np.log10(S.phz_flux_vis_unif.quantile([.9,.5,.1])).values,23.9-2.5*np.log10(K.phz_flux_vis_unif.quantile([.9,.5,.1])).values)
print('mode1',np.histogram(S.phz_phz_mode_1.round(2),np.arange(3.495,3.80,.01))[0].tolist())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=7, names="C H S a b bp c e f i k n nm q r t0 x", back=0)

# ── cell 8 · succeeded ─────────────────────────────────────────────
import os, sys, types, re, time, numpy as np
from astropy.io import fits, ascii
from scipy.integrate import cumulative_trapezoid
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); t0=time.time()
src=open(C+'/ez/igm.py').read().replace('from . import __file__ as filepath',f'filepath={C+"/ez/igm.py"!r}'); ns={}; exec(src,ns); igm=ns['Inoue14']()
h=fits.open(C+'/bp/bc03_miles_stellar_grids.fits'); print([(i,x.name,getattr(x.data,'shape',None)) for i,x in enumerate(h)])
wl=np.array(h[-1].data,float); age=np.array(h[-2].data,float); print(wl[[0,-1]],age.min(),age.max(),len(age))
dl=.002; lam=np.exp(np.arange(np.log(420),np.log(21500),dl)); edge=np.exp(np.arange(np.log(420)-dl/2,np.log(21500)+dl,dl))[:len(lam)+1]
def reb(f): c=np.interp(edge,wl,np.r_[0,cumulative_trapezoid(f,wl)]); return np.diff(c)/np.diff(edge)
ag=age if age.max()<100 else age/1e9
def calz(l):
    x=l/1e4; k=np.where(x<.63,2.659*(-2.156+1.509/x-.198/x**2+.011/x**3)+4.05,2.659*(-1.857+1.04/x)+4.05); return np.clip(k,0,None)
def smc(l): return 1.39*(l/1e4)**-1.2
T=[];nm=[]
i0=[i for i,x in enumerate(h) if getattr(x.data,'ndim',0)==2]
met=[.005,.02,.2,.4,1.,2.5,5.]
for zi in (2,4,5):
    g=np.array(h[i0[zi]].data,float)
    if g.shape[0]!=len(ag): g=g.T
    P=np.array([reb(q) for q in g])
    def comp(sfr,t):   # SFH, Alter t (Gyr): Mischung der Einzelalter
        e=np.r_[0,np.sqrt(ag[1:]*ag[:-1]) if ag[0]>0 else (ag[1:]+ag[:-1])/2,20]; w=np.array([np.trapezoid(sfr(t-np.linspace(a,min(b,t),15)),np.linspace(a,min(b,t),15)) if a<t else 0 for a,b in zip(e[:-1],e[1:])]); return w@P
    for tau in (.1,.3,1,3,99):
        for t in (.03,.1,.3,.6,1,2,4,7,11):
            if t/tau>12: continue
            s=comp(lambda x:np.exp(-np.clip(x,0,None)/tau),t)
            nu=np.interp(1500,lam,s)*1500**2/2.998e18; Ha=1.772e13*nu   # Lnu-Einheit je Hz -> Linienleuchtkraft
            for l,r in ((6563,1),(4861,.35),(4340,.16),(4102,.09),(3728,.56),(5007,.5),(4959,.17)):
                j=np.argmin(abs(lam-l)); s[j]+=Ha*r/(edge[j+1]-edge[j])
            passiv=t/tau>4
            for law,k in (('C',calz(lam)),('S',smc(lam))):
                for e in ([0] if passiv else [0,.05,.1,.15,.2,.3,.4,.5]):
                    if law=='S' and (e==0): continue
                    T.append(s*10**(-.4*e*k)); nm.append((met[zi],tau,t,law,e))
T=np.array(T); T/=np.array([np.interp(5500,lam,x) for x in T])[:,None]; print('Vorlagen',T.shape,round(time.time()-t0))
def filt(n):
    q=ascii.read(f'{C}/filt/{n}.ecsv',format='ecsv'); w=np.array(q[q.colnames[0]],float); w=w*(10 if w.max()<3000 and 'Euclid' not in n else 1); return w*(1e4 if w.max()<10 else 1),np.array(q[q.colnames[1]],float)
FN=dict(u='cfht_megacam-u',g='hsc2017-g',r='cfht_megacam-r',i='panstarrs-i',z='hsc2017-z',vis='Euclid-VIS',y='Euclid-Y',j='Euclid-J',h='Euclid-H',dg='decamDR1-g',dr='decamDR1-r',di='decamDR1-i',dz='decamDR1-z')
Fi={k:filt(v) for k,v in FN.items()}
for k,(w,t) in Fi.items(): c=np.r_[0,cumulative_trapezoid(t,w)]; print(k,'5%/50%/95% des Durchlasses',np.round(np.interp([.05,.5,.95],c/c[-1],w)))
z=np.round(np.arange(0.02,6.001,.01),2); M=np.zeros((len(z),len(T),len(Fi)),np.float32)
for a,zz in enumerate(z):
    lo=lam*(1+zz); tr=igm.full_IGM(zz,lo) if hasattr(igm,'full_IGM') else 1; W=np.array([np.interp(lo,w,t,0,0) for w,t in Fi.values()]); dlo=np.gradient(lo)
    M[a]=(T@(W*lo*dlo*tr).T)/((W/lo*dlo).sum(1)*2.998e18+1e-300)*1e18
np.savez(C+'/modelle.npz',M=M,z=z,b=np.array(list(Fi)),nm=np.array([str(x) for x in nm])); print(M.shape,np.isfinite(M).all(),round(time.time()-t0))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B a d f ls r s t x", back=0)

# ── cell 9 · succeeded ─────────────────────────────────────────────
import re,urllib.request,urllib.parse
B='nasa-irsa-euclid-q1'
def ls(pre,d='&delimiter=/'):
    x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2{d}&prefix={pre}',timeout=30).read().decode()
    return re.findall(r'<CommonPrefixes><Prefix>([^<]*)',x), re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)
t=ls('q1/MER/')[0]; print(len(t),t[:3],t[-3:])
a=[x for x in t if x.split('/')[2].startswith('10215')][0]; s=ls(a); print(s)
for x in s[0]: print(ls(x)[1][:12])

# ── Back in the earlier Python, with its variables as cell 7 left them ──
__variables__(keep=0, names="A B BN BS C Counter E F H K LITREV_DIR M N P R RF S Sd T ThreadPoolExecutor U _glob _helper _helper_files _plugins a anyK anyS b bad bp c c_f cols d e ex f g get grp h i io j k l ls m mi n nm np nw ok os p pathlib pd pq q r re s sc scan sn t t0 time ueber urllib x z zz", back=7)

# ── cell 10 · succeeded ────────────────────────────────────────────
print('chi2-Verteilung (10/25/50/75/90%)'); q=[.1,.25,.5,.75,.9]
for n,d in (('S',S),('K',K),('Nord alle',N[N.mer_spurious_flag==0])): print(n,d.phz_best_chi2.quantile(q).round(1).tolist())
N0=N[N.mer_spurious_flag==0]; hi=N0.phz_best_chi2>100
for n,d in (('Nord',N),('Fornax',F),('Süd',Sd)):
    d=d[d.mer_spurious_flag==0]; b=d.phz_best_chi2>100
    print(n,'schlechter Fit >100:',round(b.mean(),4),'davon in Spitze',round(d.phz_phz_median[b].round(2).between(3.6,3.69).mean(),4),'Spitzenverhältnis nur Fit<30',[round(float(x),2) for x in ueber(d[d.phz_best_chi2<30])],'nur >100',[round(float(x),2) for x in ueber(d[b])])
print('z-Histogramm bei chi2>100 Nord, 0..6 je 0.1'); print(np.histogram(N0.phz_phz_median[hi],np.arange(0,6.01,.1))[0].tolist())
lam0=dict(u=3712,g=4839,r=6394,i=7532,z=8901,vis=7339,y=10821,j=13664,h=17741); kb=dict(zip('u g r i z vis y j h'.split(),BN))
def sed(d): return {k:np.nanmedian(d['phz_flux_'+v+'_unif']/d.phz_flux_vis_unif) for k,v in kb.items()}
G={'S schlecht':S[S.phz_best_chi2>100],'S gut':S[S.phz_best_chi2<30],'K':K,'N schlecht sonst':N0[hi&~N0.phz_phz_median.round(2).between(3.6,3.69)]}
o=['u','g','r','vis','i','z','y','j','h']; print('Farbe relativ zu VIS'); 
for n,d in G.items(): s=sed(d); print(f'{n:18s} n={len(d):6d}',' '.join(f'{k}={s[k]:.2f}' for k in o))
print('Streuung S schlecht 16/84%',{k:np.nanpercentile(G['S schlecht']['phz_flux_'+kb[k]+'_unif']/G['S schlecht'].phz_flux_vis_unif,[16,84]).round(2).tolist() for k in o})
print('S/N Median S schlecht',{k:round(float((G['S schlecht']['phz_flux_'+kb[k]+'_unif']/G['S schlecht']['phz_fluxerr_'+kb[k]+'_unif']).replace(np.inf,np.nan).median()),1) for k in o if k!='vis'})
print('K             ',{k:round(float((K['phz_flux_'+kb[k]+'_unif']/K['phz_fluxerr_'+kb[k]+'_unif']).replace(np.inf,np.nan).median()),1) for k in o if k!='vis'})
g=S[S.phz_best_chi2>100].sample(6,random_state=1)
for _,x in g.iterrows(): print(int(x.object_id),x.phz_phz_median,round(x.phz_best_chi2),' '.join(f"{k}={x['phz_flux_'+kb[k]+'_unif']:.2f}±{x['phz_fluxerr_'+kb[k]+'_unif']:.2f}" for k in o))
# Kacheln
ti=lambda d:d.groupby('tileid').size(); s=ti(S).reindex(N0.tileid.unique()).fillna(0); k=ti(K).reindex(s.index).fillna(0)/4; e=(s-k).sort_values(ascending=False); m=len(e)//4
rng=np.random.default_rng(1); sim=[]; w=ti(N0).reindex(s.index).values; w=w/w.sum()
for _ in range(500): a=rng.multinomial(int(s.sum()),w)-rng.multinomial(int(k.sum()*4),w)/4; sim.append(np.sort(a)[::-1][:m].sum()/a.sum())
print('Kacheln',len(e),'oberstes Viertel trägt',round(e[:m].sum()/e.sum(),3),'gleichmäßig erwartet',np.percentile(sim,[2.5,50,97.5]).round(3))

# ── cell 11 · succeeded ────────────────────────────────────────────
import json
# Vorhersage 1: zweiter Haufen
p=N0.phz_phz_median.round(2)
print('Nord 4.3-5.0 je .05, chi2<30 / >100'); eb=np.arange(4.295,5.0,.05); print(np.histogram(p[N0.phz_best_chi2<30],eb)[0].tolist(),np.histogram(p[hi],eb)[0].tolist())
P2=N0[p.between(4.5,4.65)]; 
for n,d in (('4,6 schlecht',P2[P2.phz_best_chi2>100]),('4,6 gut',P2[P2.phz_best_chi2<30])): s=sed(d); print(n,len(d),' '.join(f'{k}={s[k]:.2f}' for k in o))
s1,s2=sed(P2[P2.phz_best_chi2>100]),sed(P2[P2.phz_best_chi2<30]); print('Verhältnis schlecht/gut',{k:round(s1[k]/s2[k],2) for k in o})
a1,a2=sed(G['S schlecht']),sed(G['S gut']); print('Spitze 3,64 schlecht/gut',{k:round(a1[k]/a2[k],2) for k in o})
# Süden
os_=['g','r','vis','i','z','y','j','h']; kd=dict(g=BS[0],r=BS[1],i=BS[2],z=BS[3],vis='vis',y='y',j='j',h='h')
for n,d in (('Fornax',F),('Süd',Sd)):
    d=d[(d.mer_spurious_flag==0)&d.phz_phz_median.round(2).between(3.6,3.69)]
    for m,x in (('schlecht',d[d.phz_best_chi2>100]),('gut',d[d.phz_best_chi2<30])): print(n,m,len(x),' '.join(f"{k}={np.nanmedian(x['phz_flux_'+kd[k]+'_unif']/x.phz_flux_vis_unif):.2f}" for k in os_))
# Wie viele Quellen haben überhaupt einen r-Ausreißer?
rr=N0.phz_flux_r_ext_megacam_unif/N0.phz_flux_vis_unif; print('r/VIS>2 Nord',(rr>2).sum(),(rr>2).mean(),'bei z>3',(rr[p>3]>2).sum(),'in der Spitze',(rr[p.between(3.6,3.69)]>2).sum())
RX=N0[rr>2]; print('Verteilung z der r-Ausreißer je .2:',np.histogram(RX.phz_phz_median,np.arange(0,6.1,.2))[0].tolist())
gut=S.phz_best_chi2<30; print('S: Anteil r/VIS>1,6:',(rr[S.index]>1.6).mean(),'K',(rr[K.index]>1.6).mean())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=11, names="A B C G H K N0 R S a ascii b d ex f get h i k m n o ok p q r range rng t t0 x", back=0)

# ── cell 12 · succeeded ────────────────────────────────────────────
import os,re,time,urllib.request,numpy as np,pandas as pd,warnings; warnings.simplefilter('ignore')
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); B='nasa-irsa-euclid-q1'; t0=time.time()
def get(url,rng=None):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url,headers={'Range':rng} if rng else {}),timeout=60).read()
        except Exception:
            if t==3: raise
            time.sleep(1+t)
A=pd.read_pickle(C+'/A.pkl'); N0=A[(A.dec>0)&(A.mer_spurious_flag==0)]; p=N0.phz_phz_median.round(2)
S=N0[p.between(3.6,3.69)]; K=N0[p.between(3.4,3.59)|p.between(3.7,3.89)]
Z=pd.concat([S.sample(24,random_state=20261224).assign(gr='S'),K.sample(24,random_state=20261224).assign(gr='K')]).reset_index(drop=True); Z.to_pickle(C+'/Z.pkl')
def keys(t):
    r={}
    for d,pat in (('MEGACAM','BGSUB-MOSAIC-CFIS-R'),('HSC','BGSUB-MOSAIC-WISHES-G'),('GPC','BGSUB-MOSAIC-PANSTARRS-I'),('VIS','BGSUB-MOSAIC-VIS'),('NISP','BGSUB-MOSAIC-NIR-H'),('MEGACAM','MOSAIC-CFIS-R-FLAG')):
        x=get(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=q1/MER/{t}/{d}/').decode(); m=[k for k in re.findall(r'<Key>([^<]*)</Key>',x) if pat in k]; r[pat]=m[0] if m else None
    return r
tl=[int(t) for t in Z.tileid.unique()]
with ThreadPoolExecutor(12) as ex: KY=dict(zip(tl,ex.map(keys,tl)))
HD={}
def head(k):
    b=get(f'https://{B}.s3.amazonaws.com/{k}','bytes=0-57599'); i=0
    while b[i:i+2880].find(b'END     ')<0 or (b[i:i+2880].find(b'END     ')%80): i+=2880
    h=fits.Header.fromstring(b[:i+2880].decode('ascii')); return h,i+2880
def cut(a,n=60):
    k,ra,dec=a
    if k is None: return None
    if k not in HD: HD[k]=head(k)
    h,o=HD[k]; bpp=abs(h['BITPIX'])//8; x,y=[int(round(float(v))) for v in WCS(h).wcs_world2pix(ra,dec,0)]; nx,ny=h['NAXIS1'],h['NAXIS2']; y0,y1=max(0,y-n),min(ny,y+n+1)
    b=get(f'https://{B}.s3.amazonaws.com/{k}',f'bytes={o+y0*nx*bpp}-{o+y1*nx*bpp-1}'); d=np.frombuffer(b,{-32:'>f4',32:'>i4',16:'>i2',8:'u1',-64:'>f8'}[h['BITPIX']]).reshape(y1-y0,nx)
    out=np.full((2*n+1,2*n+1),np.nan); xs=np.arange(x-n,x+n+1); ok=(xs>=0)&(xs<nx); out[y0-(y-n):y0-(y-n)+y1-y0,ok]=d[:,xs[ok]]; return out
J=[(i,b) for i in range(len(Z)) for b in KY[tl[0]]]
with ThreadPoolExecutor(10) as ex: R=list(ex.map(lambda q:cut((KY[int(Z.tileid[q[0]])][q[1]],Z.ra[q[0]],Z.dec[q[0]])),J))
pd.to_pickle({q:r for q,r in zip(J,R)},C+'/bilder.pkl'); print(len(R),sum(r is None for r in R),round(time.time()-t0)); print({b:HD[KY[tl[0]][b]][0].get('MAGZERO',HD[KY[tl[0]][b]][0].get('MAGZEROP')) for b in KY[tl[0]]})

# ── Back in the earlier Python, with its variables as cell 11 left them ──
__variables__(keep=0, names="A B BN BS C Counter E F G H K LITREV_DIR M N N0 P P2 R RF RX S Sd T ThreadPoolExecutor U _ _glob _helper _helper_files _plugins a a1 a2 anyK anyS b bad bp c c_f cols d e eb ex f g get grp gut h hi i io j json k kb kd l lam0 ls m mi n nm np nw o ok os os_ p pathlib pd pq q r range re rng rr s s1 s2 sc scan sed sim sn t t0 ti time ueber urllib w x z zz", back=11)

# ── cell 13 · succeeded ────────────────────────────────────────────
import gc
D=np.load(C+'/modelle.npz',allow_pickle=False); MM,zg,bn=D['M'],D['z'],list(D['b']); si=np.arange(1,len(zg),2); zg2=zg[si]
rng=np.random.default_rng(20261224); ti_=np.sort(rng.choice(MM.shape[1],450,replace=False)); bi=[bn.index(k) for k in ('u','g','r','i','z','vis','y','j','h')]; Kn=['u','g','r','i','z','vis','y','j','h']
Mo=MM[si][:,ti_][:,:,bi].astype(np.float32); nz,nt=Mo.shape[:2]; Mf=Mo.reshape(-1,9); Mf/=Mf[:,5:6].clip(1e-12)
from astropy.cosmology import Planck18 as cp
dV=(cp.differential_comoving_volume(zg2).value)**.3; DM=cp.distmod(zg2).value
# absolute r-Helligkeit je Modell bei VIS=1 µJy: beobachtetes Band, das Ruhe-r am nächsten liegt (Näherung)
piv=np.array([3712,4839,6394,7532,8901,7339,10821,13664,17741]); near=np.array([np.argmin(abs(np.log(piv/(6400*(1+a))))) for a in zg2]); fr=np.take_along_axis(Mo.reshape(nz,nt,9),near[:,None,None].repeat(nt,1),2)[:,:,0]
Mr1=23.9-2.5*np.log10(fr.clip(1e-9))-DM[:,None]+2.5*np.log10(1+zg2)[:,None]
def pack(d):
    f=np.stack([d['phz_flux_'+kb[k]+'_unif'].values for k in Kn],1).astype(float); s=np.stack([d['phz_fluxerr_'+kb[k]+'_unif'].values for k in Kn],1).astype(float); s[:,5]=.02
    ok=np.isfinite(f)&(s>0); be=np.array([.05,.02,.02,.02,.02,.02,.05,.05,.05]); s=np.sqrt(s**2+(be*f)**2); w=np.where(ok,1/s**2,0); return np.where(ok,f,0),w
def photz(f,w,chunk=1500):
    zm=np.empty(len(f)); cb=np.empty(len(f)); M2=(Mf**2)
    for a in range(0,len(f),chunk):
        F_,W_=f[a:a+chunk].astype(np.float32),w[a:a+chunk].astype(np.float32); X=(F_*W_)@Mf.T; Y=W_@M2.T; am=np.maximum(X,0)/np.maximum(Y,1e-20); c=(F_**2*W_).sum(1)[:,None]-am*X; mn=c.min(1); cb[a:a+chunk]=mn
        L=np.exp(-.5*np.minimum(c-mn[:,None],80)).reshape(len(F_),nz,nt); Mabs=Mr1[None]-2.5*np.log10(np.maximum(am.reshape(len(F_),nz,nt),1e-9)); L=np.where((Mabs>-24)&(Mabs<0),L,0); P=L.sum(2)*dV; P/=P.sum(1,keepdims=True)+1e-30; zm[a:a+chunk]=zg2[np.argmax(np.cumsum(P,1)>=.5,1)]
    return zm,cb
t0=time.time(); f,w=pack(S.iloc[:300]); z1,c1=photz(f,w); print('300 Quellen',round(time.time()-t0,1),'s; Median χ²',np.median(c1)); print(np.histogram(z1,np.arange(0,6.1,.2))[0].tolist()); print('in 3.5-3.75:',np.mean((z1>=3.5)&(z1<=3.75)))
gN=N0[(N0.phz_best_chi2<15)&N0.phz_phz_median.between(.3,1.5)].sample(400,random_state=1); f,w=pack(gN); z2,c2=photz(f,w); print('Kontrolle normale Galaxien: Streuung',np.median(abs(z2-gN.phz_phz_median)/(1+gN.phz_phz_median)),'Ausreißer',np.mean(abs(z2-gN.phz_phz_median)/(1+gN.phz_phz_median)>.15),np.median(c2))

# ── cell 14 · succeeded ────────────────────────────────────────────
Mo=Mf.reshape(nz,nt,9); fr=np.take_along_axis(Mo,near[:,None,None].repeat(nt,1),2)[:,:,0]
Mr1=(23.9-2.5*np.log10(fr.clip(1e-9))-DM[:,None]+2.5*np.log10(1+zg2)[:,None]).astype(np.float32)
f,w=pack(S.iloc[:300]); z1,c1=photz(f,w); print(np.histogram(z1,np.arange(0,6.1,.2))[0].tolist()); print('S: Median χ²',np.median(c1),'eigene z in 3.5-3.75:',np.mean((z1>=3.5)&(z1<=3.75)))
f,w=pack(gN); z2,c2=photz(f,w); dz=(z2-gN.phz_phz_median.values)/(1+gN.phz_phz_median.values); print('normale Galaxien: Versatz',np.median(dz).round(3),'Streuung',(1.48*np.median(abs(dz-np.median(dz)))).round(3),'Ausreißer',np.mean(abs(dz)>.15),'χ²',np.median(c2))

# ── cell 15 · succeeded ────────────────────────────────────────────
t0=time.time()
np.seterr(divide='ignore',invalid='ignore')
Hz=N0[p>3]; oth=Hz[~Hz.phz_phz_median.round(2).between(3.4,3.89)]; lo_=N0[p<=3]
smp=[(S.sample(2000,random_state=2),len(S)/2000),(K.sample(2000,random_state=2),len(K)/2000),(oth.sample(1500,random_state=2),len(oth)/1500),(lo_.sample(3000,random_state=2),len(lo_)/3000)]
SM=pd.concat([a for a,_ in smp]); wt=np.concatenate([np.full(len(a),b) for a,b in smp]); f,w=pack(SM); inS=np.arange(len(SM))<2000
def spz(z): s=(wt*((z>=3.52)&(z<=3.72))).sum(); e=(wt*(((z>=3.22)&(z<=3.42))|((z>=3.82)&(z<=4.02)))).sum()/2; return s,e,s-e
out={}
z0,c0=photz(f,w); r0=spz(z0); out['alle Bänder']=(r0,np.mean((z0[inS]>=3.52)&(z0[inS]<=3.72)))
for j,kx in enumerate(Kn):
    w1=w.copy(); w1[:,j]=0
    zz,_=photz(f,w1); out['ohne '+kx]=(spz(zz),np.mean((zz[inS]>=3.52)&(zz[inS]<=3.72)))
    if kx=='r': zr=zz
print('gewichtet: Spitze, erwartet, Überschuss | Anteil der Katalog-Spitze, der dort bleibt')
for k_,(a,b) in out.items(): print(f'{k_:12s} {a[0]:8.0f} {a[1]:8.0f} {a[2]:8.0f}  ({a[2]/r0[2]:.2f}) | {b:.2f}')
print('Katalog-Spitze ohne r: z-Quantile',np.quantile(zr[inS],[.1,.25,.5,.75,.9]))
# Einspritzversuch
nq=N0[(N0.phz_best_chi2<15)&N0.phz_phz_median.between(.3,1.5)].sample(1500,random_state=7); f,w=pack(nq)
print('Einspritzung: Anteil bei 3,52-3,72 / 4,5-4,8 / Median z')
za,_=photz(f,w); print('unverändert',np.mean((za>=3.52)&(za<=3.72)).round(3),np.mean((za>=4.5)&(za<=4.8)).round(3),np.median(za))
for kx in ('g','r','i','z'):
    for fac in (1.5,2,3,5):
        f1=f.copy(); j=Kn.index(kx); f1[:,j]*=fac; w1=w.copy(); be={'g':.02,'r':.02,'i':.02,'z':.02}[kx]; s2=1/w[:,j]-(be*f[:,j])**2; w1[:,j]=np.where(w[:,j]>0,1/(s2+(be*f1[:,j])**2),0)
        zb,_=photz(f1,w1); print(kx,'×',fac,np.mean((zb>=3.52)&(zb<=3.72)).round(3),np.mean((zb>=4.5)&(zb<=4.8)).round(3),np.median(zb))
print(round(time.time()-t0),'s')

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=15, names="C G H R Z a b d f g i m n r s", back=0)

# ── cell 16 · succeeded ────────────────────────────────────────────
import os,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); R=pd.read_pickle(C+'/bilder.pkl'); Z=pd.read_pickle(C+'/Z.pkl')
bs=['BGSUB-MOSAIC-WISHES-G','BGSUB-MOSAIC-CFIS-R','BGSUB-MOSAIC-VIS','BGSUB-MOSAIC-PANSTARRS-I','BGSUB-MOSAIC-NIR-H']
for gr in 'SK':
    ix=Z.index[Z.gr==gr]; fig,ax=plt.subplots(12,10,figsize=(13,15.8))
    for n,i in enumerate(ix):
        for m,b in enumerate(bs):
            a=ax[n%12,m+5*(n//12)]; d=R[(i,b)]; md=np.nanmedian(d); s=1.48*np.nanmedian(abs(d-md)); a.imshow(d,origin='lower',cmap='gray_r',vmin=md-2*s,vmax=md+12*s); a.set_xticks([]); a.set_yticks([]); a.plot([60-14,60-7],[60,60],'r',lw=.8); a.plot([60,60],[60-14,60-7],'r',lw=.8)
            if n%12==0: a.set_title(['g','r','VIS','i','H'][m],fontsize=9)
            if m==0: a.set_ylabel(f"{i} r/V {Z.phz_flux_r_ext_megacam_unif[i]/Z.phz_flux_vis_unif[i]:.1f}\nχ² {Z.phz_best_chi2[i]:.0f}",fontsize=7)
    fig.subplots_adjust(.03,.01,.99,.97,.03,.03); fig.savefig(f'{C}/mont_{gr}.png',dpi=100); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C G RF a b bp c cols d e ex f g get i ix j k ls m md n o out q r range rng s scan t t0 w x", back=0)

# ── cell 17 · succeeded ────────────────────────────────────────────
import os,io,re,time,urllib.request,urllib.parse,numpy as np,pandas as pd,pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); t0=time.time()
def get(url,rng=None):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url,headers={'Range':rng} if rng else {}),timeout=40).read()
        except Exception:
            if t==3: raise
            time.sleep(1+t)
def ls(b,pre):
    out=[];tok=''
    while True:
        x=get(f'https://{b}.s3.amazonaws.com/?list-type=2&prefix={pre}'+(f'&continuation-token={urllib.parse.quote(tok)}' if tok else '')).decode()
        out+=[(b,k,int(s)) for k,s in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)]
        m=re.search(r'<NextContinuationToken>([^<]*)',x)
        if not m: return out
        tok=m.group(1)
class RF(io.RawIOBase):
    def __init__(s,u,n): s.u,s.n,s.p,s.c=u,n,0,[]
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def tell(s): return s.p
    def load(s,a,b): a=max(0,a); s.c.append((a,b,get(s.u,f'bytes={a}-{b-1}')))
    def readinto(s,b):
        n=min(len(b),s.n-s.p)
        if n<=0: return 0
        for a,e,d in s.c:
            if a<=s.p and s.p+n<=e: x=d[s.p-a:s.p-a+n]; break
        else: x=get(s.u,f'bytes={s.p}-{s.p+n-1}')
        b[:len(x)]=x; s.p+=len(x); return len(x)
cols=['ra','dec','phot_g_mean_mag']; box=(257,282,61.9,70.1)
def scan(a):
    b,k,n=a; fo=RF(f'https://{b}.s3.amazonaws.com/{k}',n); fo.load(n-400_000,n); f=pq.ParquetFile(fo,pre_buffer=False); md=f.metadata; g0=md.row_group(0); ix={g0.column(j).path_in_schema:j for j in range(md.num_columns)}; out=[]
    for i in range(md.num_row_groups):
        g=md.row_group(i); s=[g.column(ix[c]).statistics for c in ('ra','dec')]
        if all(x is not None and x.has_min_max for x in s) and (s[0].max<box[0] or s[0].min>box[1] or s[1].max<box[2] or s[1].min>box[3]): continue
        for c in cols:
            q=g.column(ix[c]); o=min(q.dictionary_page_offset or q.data_page_offset,q.data_page_offset); fo.load(o,o+q.total_compressed_size)
        d=f.read_row_group(i,columns=cols,use_threads=False).to_pandas(); out.append(d[(d.phot_g_mean_mag<15)&d.ra.between(*box[:2])&d.dec.between(*box[2:])]); fo.c=fo.c[:1]
    return pd.concat(out) if out else None
bp=lambda k:(lambda m:int(m[2])//4**int(m[1]))(re.search(r'Norder=(\d+)/.*Npix=(\d+)',k))
g=[x for x in ls('stpubdata','gaia/gaia_dr3/public/hats/gaia/') if 'Npix' in x[1] and bp(x[1]) in (2,3)]; print(len(g),round(time.time()-t0),flush=True)
with ThreadPoolExecutor(16) as ex: r=[x for x in ex.map(scan,g) if x is not None]
G=pd.concat(r).drop_duplicates(); G.to_csv(C+'/gaia15.csv',index=False); print(len(G),(G.phot_g_mean_mag<12).sum(),round(time.time()-t0))

# ── Back in the earlier Python, with its variables as cell 15 left them ──
__variables__(keep=0, names="A B BN BS C Counter D DM E F G H Hz K Kn LITREV_DIR M MM Mf Mo Mr1 N N0 P P2 R RF RX S SM Sd T ThreadPoolExecutor U _ _glob _helper _helper_files _plugins a a1 a2 anyK anyS b bad be bi bn bp c c0 c1 c2 c_f cols cp d dV dz e eb ex f f1 fac fr g gN gc get grp gut h hi i inS io ix j json k k_ kb kd kx l lam0 lo_ ls m md mi n near nm np nq nt nw nz o ok os os_ oth out p pack pathlib pd photz piv pq q r r0 range re rng rr s s1 s2 sc scan sed si sim smp sn spz t t0 ti ti_ time ueber urllib w w1 wt x z z0 z1 z2 za zb zg zg2 zr zz", back=15)

# ── cell 18 · succeeded ────────────────────────────────────────────
from scipy.spatial import cKDTree
Ga=pd.read_csv(C+'/gaia15.csv')
def kreuz(d,gmax=10,gmin=0,rmin=20,rmax=300,b=4):
    s=Ga[(Ga.phot_g_mean_mag<gmax)&(Ga.phot_g_mean_mag>=gmin)]; xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
    T=cKDTree(xyz(s.ra.values,s.dec.values)); L=T.query_ball_point(xyz(d.ra.values,d.dec.values),2*np.sin(np.radians(rmax/3600)/2)); i=np.repeat(np.arange(len(d)),[len(l) for l in L]); j=np.array([q for l in L for q in l],int)
    dy=(d.dec.values[i]-s.dec.values[j])*3600; dx=(d.ra.values[i]-s.ra.values[j])*3600*np.cos(np.radians(s.dec.values[j])); r=np.hypot(dx,dy); m=r>rmin; dx,dy,i=dx[m],dy[m],i[m]
    c0=(abs(dx)<b)|(abs(dy)<b); u,v=(dx+dy)/2**.5,(dx-dy)/2**.5; c1=(abs(u)<b)|(abs(v)<b); return len(set(i[c0])),len(set(i[c1])),dx,dy
gutK=K[K.phz_best_chi2<30]; Sb=S[S.phz_best_chi2>100]; Sg=S[S.phz_best_chi2<30]; ctrl=N0[(N0.phz_best_chi2<30)].sample(60000,random_state=3)
for n,d in (('Spitze schlecht',Sb),('Spitze gut',Sg),('Nachbarn gut',gutK),('alle Galaxien gut',ctrl)):
    a,b_,_,_=kreuz(d); a2,b2,_,_=kreuz(d,13,0,10,300); print(f'{n:18s} n={len(d):6d} G<10: Kreuz {a} ({a/len(d):.3f}), gedreht {b_} ({b_/len(d):.3f}), Verhältnis {a/max(b_,1):.1f} | G<13, ab 10″: {a2/len(d):.3f} / {b2/len(d):.3f}')
_,_,dx,dy=kreuz(Sb); ang=np.degrees(np.arctan2(dy,dx))%90; print('Winkel mod 90, je 5°:',np.histogram(ang,np.arange(0,91,5))[0].tolist())
_,_,dx,dy=kreuz(ctrl); print('Kontrolle:             ',np.histogram(np.degrees(np.arctan2(dy,dx))%90,np.arange(0,91,5))[0].tolist())
rv=lambda d:d.phz_flux_r_ext_megacam_unif/d.phz_flux_vis_unif
print('r/VIS>1,6: Spitze',(rv(S)>1.6).mean().round(3),'Nachbarn',(rv(K)>1.6).mean().round(3),'alle',(rv(N0)>1.6).mean().round(4)); X=S[rv(S)>1.6]; print('Spitzenverhältnis ohne r-Ausreißer (r/VIS>1,6 entfernt)',[round(float(q),2) for q in ueber(N0[~(rv(N0)>1.6)])],'nur r-Ausreißer',[round(float(q),2) for q in ueber(N0[rv(N0)>1.6])])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C LITREV_DIR _helper _helper_files _plugins f g i l n r s t", back=0)

# ── cell 19 · succeeded ────────────────────────────────────────────
import glob as _glob, os, pathlib, subprocess, re
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
_helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-lit-review/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
_helper = pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found")
LITREV_DIR = str(_helper.parent)
exec(_helper.read_text())
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
for i in ['2611.17832','2503.13783','2503.15302','2511.02926','2611.16510']:
    f=arxiv_pdf(i,folder=C); subprocess.run(['pdftotext',f,f[:-4]+'.txt'],stderr=subprocess.DEVNULL)
    t=open(f[:-4]+'.txt').read().split('\n'); print('==',i,t[0:3],len(t))
    for n,l in enumerate(t):
        if re.search(r'spike|satellite trail|trails|bleed|streak|ghost|transient',l,re.I): print(n,l[:230])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C LITREV_DIR _helper _helper_files _plugins f g i l n r s t z", back=0)

# ── cell 20 · succeeded ────────────────────────────────────────────
import glob as _glob, os, pathlib, subprocess, re
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
_helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-lit-review/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
_helper = pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found")
LITREV_DIR = str(_helper.parent)
exec(_helper.read_text())
C=os.path.join(os.environ['CS_WORKDIR'],'.cache')
for i in ['2611.16602','2611.16533']:
    f=arxiv_pdf(i,folder=C); subprocess.run(['pdftotext',f,f[:-4]+'.txt'],stderr=subprocess.DEVNULL)
    t=open(f[:-4]+'.txt').read().split('\n'); print('==',i,t[0:3],len(t))
    for n,l in enumerate(t):
        if re.search(r'spike|satellite trail|trail|bleed|streak|photo-z|photometric redshift|single.exposure|outlier rej|artefact',l,re.I): print(n,l[:260])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="A C G Ga K N0 S _ a b c c0 c1 d dx dy e f gut i j k l m n p q r rv s ueber", back=0)

# ── cell 21 · succeeded ────────────────────────────────────────────
import os,numpy as np,pandas as pd
from scipy.spatial import cKDTree
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); A=pd.read_pickle(C+'/A.pkl'); N0=A[(A.dec>0)&(A.mer_spurious_flag==0)].reset_index(drop=True); del A
p=N0.phz_phz_median.round(2); S=N0[p.between(3.6,3.69)]; K=N0[p.between(3.4,3.59)|p.between(3.7,3.89)]; Ga=pd.read_csv(C+'/gaia15.csv')
def ueber(d):
    q=d.phz_phz_median.round(2); s=q.between(3.6,3.69).sum(); e=(q.between(3.4,3.59).sum()+q.between(3.7,3.89).sum())/4; return int(s),round(float(e),1),round(float(s/e),2)
def paare(d,gmax,gmin=0,rmin=20,rmax=300):
    s=Ga[(Ga.phot_g_mean_mag<gmax)&(Ga.phot_g_mean_mag>=gmin)]; xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
    L=cKDTree(xyz(s.ra.values,s.dec.values)).query_ball_point(xyz(d.ra.values,d.dec.values),2*np.sin(np.radians(rmax/3600)/2)); i=np.repeat(np.arange(len(d)),[len(l) for l in L]); j=np.array([q for l in L for q in l],int)
    dy=(d.dec.values[i]-s.dec.values[j])*3600; dx=(d.ra.values[i]-s.ra.values[j])*3600*np.cos(np.radians(s.dec.values[j])); m=np.hypot(dx,dy)>rmin; return i[m],dx[m],dy[m]
def kr(d,b=4,**k):
    i,dx,dy=paare(d,**k); c0=(abs(dx)<b)|(abs(dy)<b); u,v=(dx+dy)/2**.5,(dx-dy)/2**.5; c1=(abs(u)<b)|(abs(v)<b); return len(set(i[c0])),len(set(i[c1]))
rv=N0.phz_flux_r_ext_megacam_unif/N0.phz_flux_vis_unif
G={'Spitze schlecht (χ²>100)':S[S.phz_best_chi2>100],'Spitze gut (χ²<30)':S[S.phz_best_chi2<30],'Nachbarn gut':K[K.phz_best_chi2<30],'alle Galaxien gut':N0[N0.phz_best_chi2<30].sample(80000,random_state=3),'alle r/VIS>2':N0[rv>2]}
for n,d in G.items():
    a,b=kr(d,gmax=10); c,e=kr(d,gmax=13,rmin=10); print(f'{n:26s} n={len(d):6d} G<10: Kreuz {a} ({a/len(d):.3f}) gedreht {b} ({b/len(d):.3f}) Verh. {a/max(b,1):.1f} | G<13 ab 10″: {c/len(d):.3f}/{e/len(d):.3f} {c/max(e,1):.1f}')
for n in ('Spitze schlecht (χ²>100)','alle Galaxien gut'):
    _,dx,dy=paare(G[n],10); print(n,'Winkel mod 90 je 5°',np.histogram(np.degrees(np.arctan2(dy,dx))%90,np.arange(0,91,5))[0].tolist())
q=rv; print('r/VIS>1,6: Spitze',(q[S.index]>1.6).mean().round(3),'Nachbarn',(q[K.index]>1.6).mean().round(3),'alle',(q>1.6).mean().round(4)); 
for c in (1.4,1.6,2): print('Schwelle',c,'ohne r-Ausreißer',ueber(N0[~(q>c)]),'nur',ueber(N0[q>c]),'entfernt',round((q>c).mean(),4))
i_,_,_=paare(G['Spitze schlecht (χ²>100)'],13,rmin=0,rmax=20); print('Spitze schlecht näher als 20″ an G<13',len(set(i_))/len(G['Spitze schlecht (χ²>100)']))
N0.to_pickle(C+'/N0.pkl')

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B d e f ls q r x", back=0)

# ── cell 22 · succeeded ────────────────────────────────────────────
import re,urllib.request
def ls(B,pre,d='&delimiter=/'):
    x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2{d}&prefix={pre}',timeout=30).read().decode()
    return re.findall(r'<CommonPrefixes><Prefix>([^<]*)',x), re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)[:6]
B='nasa-irsa-euclid-dr1'
for q in ('','dr1/','contributed/dr1/','contributed/dr1/hats/','contributed/dr1/merged_objects/','dr1/catalogs/'): 
    try: print(q,ls(B,q))
    except Exception as e: print(q,repr(e))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C N0 T c d f k p q r t x", back=0)

# ── cell 23 · succeeded ────────────────────────────────────────────
import re,urllib.request,os,pandas as pd
def raw(B,pre,d='&delimiter=/',extra=''): return urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2{d}&prefix={pre}{extra}',timeout=30).read().decode()
B='nasa-irsa-euclid-dr1'
for q in ('contributed/dr1/hats/reformatted_catalogs/','dr1/catalogs/PHZ_PF_OUTPUT_CATALOG/','dr1/catalogs/PHZ_DEEP_OUTPUT_CATALOG/','dr1/catalogs/MER_FINAL_CATALOG/'):
    x=raw(B,q); p=re.findall(r'<CommonPrefixes><Prefix>([^<]*)',x); k=re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x); print(q,len(p),p[:8],p[-2:],k[:4],'trunc' if 'IsTruncated>true' in x else '')
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); N0=pd.read_pickle(C+'/N0.pkl'); t=sorted(N0.tileid.astype(int).unique()); print(len(t),t[:3],t[-3:])
for T in (t[40],t[60]):
    for c in ('PHZ_PF_OUTPUT_CATALOG','PHZ_DEEP_OUTPUT_CATALOG','MER_FINAL_CATALOG'):
        x=raw(B,f'dr1/catalogs/{c}/{T}/',d=''); print(T,c,re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)[:8])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B RF b c d f get k m n o p q r range s t w x", back=0)

# ── cell 24 · succeeded ────────────────────────────────────────────
import re,urllib.request,io,time,numpy as np,pyarrow.parquet as pq
B='nasa-irsa-euclid-dr1'
def get(u,r=None):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'Range':r} if r else {}),timeout=40).read()
        except Exception:
            if t==3: raise
            time.sleep(1)
x=get(f'https://{B}.s3.amazonaws.com/?list-type=2&delimiter=/&prefix=contributed/dr1/hats/reformatted_catalogs/').decode()
n=[p.split('/')[-2] for p in re.findall(r'<CommonPrefixes><Prefix>([^<]*)',x)]; print([k for k in n if 'phz' in k or 'photo' in k or 'mer_cat' in k])
class RF(io.RawIOBase):
    def __init__(s,u,n): s.u,s.n,s.p=u,n,0
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def tell(s): return s.p
    def readinto(s,b):
        m=min(len(b),s.n-s.p)
        if m<=0: return 0
        d=get(s.u,f'bytes={s.p}-{s.p+m-1}'); b[:len(d)]=d; s.p+=len(d); return len(d)
for c in [k for k in n if re.search('photo_z|phz_photo|deep_survey_photometry|catalogue_deep_survey$',k)][:6]:
    x=get(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=contributed/dr1/hats/reformatted_catalogs/{c}/').decode(); k=[q for q in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x) if 'Npix' in q[0]]; print(c,len(k),k[:2],k[-1])
    if k:
        f=pq.ParquetFile(RF(f'https://{B}.s3.amazonaws.com/{k[0][0]}',int(k[0][1]))); print('   ',f.metadata.num_rows,f.schema_arrow.names[:70])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C D H RF a b bp c cols d e ex f g get i ix j k ls m md n o out q r range rng rv s scan t t0 w x z", back=0)

# ── cell 25 · succeeded ────────────────────────────────────────────
import re,urllib.request,urllib.parse,io,os,time,numpy as np,pandas as pd,pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); B='nasa-irsa-euclid-dr1'; t0=time.time()
def get(u,r=None):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'Range':r} if r else {}),timeout=40).read()
        except Exception:
            if t==3: raise
            time.sleep(1)
def ls(pre):
    out=[];tok=''
    while True:
        x=get(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix={pre}'+(f'&continuation-token={urllib.parse.quote(tok)}' if tok else '')).decode(); out+=[(k,int(s)) for k,s in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)]; m=re.search(r'<NextContinuationToken>([^<]*)',x)
        if not m: return out
        tok=m[1]
class RF(io.RawIOBase):
    def __init__(s,u,n): s.u,s.n,s.p,s.c=u,n,0,[]
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def tell(s): return s.p
    def load(s,a,b): a=max(0,a); s.c.append((a,b,get(s.u,f'bytes={a}-{b-1}')))
    def readinto(s,b):
        n=min(len(b),s.n-s.p)
        if n<=0: return 0
        for a,e,d in s.c:
            if a<=s.p and s.p+n<=e: x=d[s.p-a:s.p-a+n]; break
        else: x=get(s.u,f'bytes={s.p}-{s.p+n-1}')
        b[:len(x)]=x; s.p+=len(x); return len(x)
cols=['ra_from_object_id','dec_from_object_id','object_id','phz_median','phz_classification','phz_flags','best_chi2','flux_vis_unif','flux_r_ext_megacam_unif','flux_g_ext_hsc_unif','flux_i_ext_panstarrs_unif','fluxerr_r_ext_megacam_unif']
def scan(a):
    k,n=a; f0=RF(f'https://{B}.s3.amazonaws.com/{k}',n); f0.load(n-3_000_000,n); f=pq.ParquetFile(f0,pre_buffer=False); md=f.metadata; g0=md.row_group(0); ix={g0.column(j).path_in_schema:j for j in range(md.num_columns)}; o=[]
    for i in range(md.num_row_groups):
        g=md.row_group(i); s=[g.column(ix[c]).statistics for c in cols[:2]]
        if s[0].max<262 or s[0].min>277 or s[1].max<63 or s[1].min>69: continue
        for c in cols:
            q=g.column(ix[c]); z=min(q.dictionary_page_offset or q.data_page_offset,q.data_page_offset); f0.load(z,z+q.total_compressed_size)
        d=f.read_row_group(i,columns=cols,use_threads=False).to_pandas(); f0.c=f0.c[:1]; o.append(d[(d.phz_classification==2)&(d.phz_flags==0)&(d.flux_vis_unif>.912)&d.dec_from_object_id.between(63,69)])
    return pd.concat(o) if o else None
bp=lambda k:(lambda m:int(m[2])//4**int(m[1]))(re.search(r'Norder=(\d+)/.*Npix=(\d+)',k)); H=[x for x in ls('contributed/dr1/hats/reformatted_catalogs/phz_photo_z_deep_visits/euclid_dr1_reformatted_catalogs_phz_photo_z_deep_visits-hats/dataset/') if 'Npix' in x[0] and bp(x[0]) in (2,3)]
print(len(H),sum(x[1] for x in H)/1e9,round(time.time()-t0),flush=True); rng=np.random.default_rng(5); H=[H[i] for i in rng.permutation(len(H))[:18]]
with ThreadPoolExecutor(9) as ex: r=[x for x in ex.map(scan,H) if x is not None]
D=pd.concat(r); D.to_pickle(C+'/dr1.pkl'); q=D.phz_median.round(2)
def ue(q): s=q.between(3.6,3.69).sum(); e=(q.between(3.4,3.59).sum()+q.between(3.7,3.89).sum())/4; return int(s),float(e),round(float(s/max(e,1)),2)
rv=D.flux_r_ext_megacam_unif/D.flux_vis_unif; print(len(D),'z>3:',(q>3).sum(),'Spitze',ue(q),'4.55-4.7',int(q.between(4.55,4.69).sum())); print('Hist 3-5 je .1',np.histogram(q,np.arange(2.995,5.0,.1))[0].tolist()); print('r/VIS>2',(rv>2).mean(),'>1,4',(rv>1.4).mean(),'Median z der r-Ausreißer',D.phz_median[rv>2].median(),'Anteil z>3 darin',(D.phz_median[rv>2]>3).mean(),'chi2',D.best_chi2[rv>2].median(),D.best_chi2[rv<1.2].median(),round(time.time()-t0))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C E Ga M N0 Z bad d dx dy e g i j m n p q r rv s t0 w", back=0)

# ── cell 26 · succeeded ────────────────────────────────────────────
import os,re,urllib.request,numpy as np,pandas as pd,time
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits; from astropy.wcs import WCS
from scipy.spatial import cKDTree
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); B='nasa-irsa-euclid-q1'; t0=time.time()
Z=pd.read_pickle(C+'/Z.pkl'); N0=pd.read_pickle(C+'/N0.pkl'); Ga=pd.read_csv(C+'/gaia15.csv')
def xyz(r,e): r,e=np.radians(np.asarray(r)),np.radians(np.asarray(e)); return np.stack([np.cos(e)*np.cos(r),np.cos(e)*np.sin(r),np.sin(e)],1)
# DESI: wahre Entfernungen der Quellen mit r-Ausreißer
E=pd.read_csv('eingaben/Experiment-5.6/data/EXP-003_DESI_rilwhyfh74izel8d.txt'); E=E[E.deltachi2>40]
d,j=cKDTree(xyz(E.mean_fiber_ra,E.mean_fiber_dec)).query(xyz(N0.ra,N0.dec)); m=d<2*np.sin(np.radians(.5/3600)/2); M=N0[m].copy(); M['zD']=E.z.values[j[m]]; M['typ']=E.spectype.values[j[m]]; M['rv']=M.phz_flux_r_ext_megacam_unif/M.phz_flux_vis_unif; M['p']=M.phz_phz_median.round(2)
sp=M[M.p.between(3.6,3.69)]; print('Spitze mit DESI',len(sp)); print(sp[['p','zD','typ','rv','phz_best_chi2']].round(2).to_string())
g=M[(M.typ=='GALAXY')]; bad=abs(g.p-g.zD)/(1+g.zD)>.15
for n,q in (('r/VIS>1,6',g.rv>1.6),('r/VIS<=1,6',g.rv<=1.6)): print('DESI-Galaxien',n,q.sum(),'falsche Entfernung',round(bad[q].mean(),3))
print('r/VIS>1,6 und DESI 0.1-1.5: Anteil', (g.rv>1.6)[g.zD.between(.1,1.5)].mean().round(4), 'falsch', bad[(g.rv>1.6)&g.zD.between(.1,1.5)].mean().round(3), 'sonst', bad[(g.rv<=1.6)&g.zD.between(.1,1.5)].mean().round(3))
# Sterne neben den Beispielen
for i in (16,18,14,8,10,22,17,12,9):
    s=Ga.copy(); s['dx']=(s.ra-Z.ra[i])*np.cos(np.radians(Z.dec[i]))*3600; s['dy']=(s.dec-Z.dec[i])*3600; s['r']=np.hypot(s.dx,s.dy); w=s[(s.r<400)&(s.phot_g_mean_mag<12)].sort_values('phot_g_mean_mag').head(3); print(i,Z.object_id[i],w[['phot_g_mean_mag','dx','dy']].round(1).values.tolist())

# ── cell 27 · failed — left out: it did not succeed, so a re-run skips it ──

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C D E G Ga N0 T X _ a b bad c0 c1 d dx dy e f i j k kr l m n q r rv s ue x xyz z zz", back=0)

# ── cell 28 · succeeded ────────────────────────────────────────────
import os,re,urllib.request,numpy as np,pandas as pd
from scipy.spatial import cKDTree
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); D=pd.read_pickle(C+'/dr1.pkl').reset_index(drop=True); Ga=pd.read_csv(C+'/gaia15.csv'); N0=pd.read_pickle(C+'/N0.pkl')
print(D.describe().T.iloc[:,:8].round(3).to_string()); print('r-Fehler: NaN',D.fluxerr_r_ext_megacam_unif.isna().mean(),'0',(D.fluxerr_r_ext_megacam_unif==0).mean(),'>0',(D.fluxerr_r_ext_megacam_unif>0).mean())
D['ra']=D.ra_from_object_id; D['dec']=D.dec_from_object_id; D['rv']=D.flux_r_ext_megacam_unif/D.flux_vis_unif; D['iv']=D.flux_i_ext_panstarrs_unif/D.flux_vis_unif
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
def kr(d,gmax=10,rmin=20,rmax=300,b=4):
    s=Ga[Ga.phot_g_mean_mag<gmax]; L=cKDTree(xyz(s.ra.values,s.dec.values)).query_ball_point(xyz(d.ra.values,d.dec.values),2*np.sin(np.radians(rmax/3600)/2)); i=np.repeat(np.arange(len(d)),[len(l) for l in L]); j=np.array([q for l in L for q in l],int)
    dy=(d.dec.values[i]-s.dec.values[j])*3600; dx=(d.ra.values[i]-s.ra.values[j])*3600*np.cos(np.radians(s.dec.values[j])); m=np.hypot(dx,dy)>rmin; i,dx,dy=i[m],dx[m],dy[m]; c0=(abs(dx)<b)|(abs(dy)<b); u,v=(dx+dy)/2**.5,(dx-dy)/2**.5; c1=(abs(u)<b)|(abs(v)<b); return len(set(i[c0])),len(set(i[c1]))
X=D[D.rv>2]; G=D[D.rv<1.2].sample(60000,random_state=1)
for n,d in (('r/VIS>2',X),('normal',G)): a,b=kr(d); print('DR1 Kreuz',n,len(d),a,b,round(a/max(b,1),1),'Anteil',round(a/len(d),3))
E=pd.read_csv('eingaben/Experiment-5.6/data/EXP-003_DESI_rilwhyfh74izel8d.txt'); E=E[(E.deltachi2>40)&(E.spectype=='GALAXY')&E.z.between(.1,1.5)]; T=cKDTree(xyz(E.mean_fiber_ra.values,E.mean_fiber_dec.values))
def desi(d,z,rv):
    q,j=T.query(xyz(d.ra.values,d.dec.values)); m=q<2*np.sin(np.radians(.5/3600)/2); zz=E.z.values[j[m]]; bad=abs(d[z].values[m]-zz)/(1+zz)>.15; r=rv.values[m]; return {k:(int(s.sum()),round(float(bad[s].mean()),3)) for k,s in (('r/VIS>1,6',r>1.6),('sonst',r<=1.6))}
print('falsche Entfernung bei DESI-Galaxien (n, Anteil): Q1',desi(N0,'phz_phz_median',N0.phz_flux_r_ext_megacam_unif/N0.phz_flux_vis_unif),'DR1',desi(D,'phz_median',D.rv))
f=N0.mer_flag_r_ext_megacam!=0; r=N0.phz_flux_r_ext_megacam_unif/N0.phz_flux_vis_unif; print('Q1 r-Warnmarke gesetzt: r/VIS>2',f[r>2].mean().round(3),'normal',f[r<1.2].mean().round(3)); print('Marken',N0.mer_flag_r_ext_megacam[r>2].value_counts(normalize=True).head(6).round(3).to_dict(),'normal',N0.mer_flag_r_ext_megacam[r<1.2].value_counts(normalize=True).head(6).round(3).to_dict())
i=N0.phz_flux_i_ext_panstarrs_unif/N0.phz_flux_vis_unif; print('i/VIS>3,5: Q1',(i>3.5).mean().round(4),'DR1',(D.iv>3.5).mean().round(4),'| r/VIS>3,5: Q1',(r>3.5).mean().round(4),'DR1',(D.rv>3.5).mean().round(4),'| r/VIS>2 Q1',(r>2).mean().round(4),'DR1',(D.rv>2).mean().round(4))
def ue(q): q=q.round(2); s=q.between(3.6,3.69).sum(); e=(q.between(3.4,3.59).sum()+q.between(3.7,3.89).sum())/4; return int(s),float(e),round(float(s/max(e,1)),2)
print('DR1 Spitze unter r-Ausreißern',ue(X.phz_median)); B='nasa-irsa-euclid-dr1'; x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=dr1/VMPZ_HEALPIX_INFO_MAP/',timeout=30).read().decode(); k=[q.split('/')[-1] for q in re.findall(r'<Key>([^<]*)</Key>',x)]; print(len(k),sorted({re.sub(r'[-_]?\d{4,}.*','',q) for q in k})[:60])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C G Ga N0 R T X Z _ a ascii ax b bs cut d ex f fig g get h i j k l m md n nm o q r range s t t0 x", back=0)

# ── cell 29 · succeeded ────────────────────────────────────────────
import os,re,time,urllib.request,numpy as np,pandas as pd,warnings; warnings.simplefilter('ignore')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from concurrent.futures import ThreadPoolExecutor
from astropy.io import fits, ascii; from astropy.wcs import WCS; from scipy.spatial import cKDTree
try: exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded"); apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); B='nasa-irsa-euclid-q1'; Z=pd.read_pickle(C+'/Z.pkl'); N0=pd.read_pickle(C+'/N0.pkl'); Ga=pd.read_csv(C+'/gaia15.csv'); t0=time.time()
def get(u,r=None):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'Range':r} if r else {}),timeout=90).read()
        except Exception:
            if t==3: raise
            time.sleep(1)
def cut(a,n=200):
    i,d,pat=a; T=int(Z.tileid[i]); x=get(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=q1/MER/{T}/{d}/').decode(); k=[q for q in re.findall(r'<Key>([^<]*)</Key>',x) if pat in q][0]
    b=get(f'https://{B}.s3.amazonaws.com/{k}','bytes=0-57599'); j=0
    while not re.search(rb'(^|.{80})*?END {77}',b[j:j+2880]) and j<54720: j+=2880
    h=fits.Header.fromstring(b[:j+2880].decode('ascii')); o=j+2880; X,Y=[int(round(float(v))) for v in WCS(h).wcs_world2pix(Z.ra[i],Z.dec[i],0)]; nx=h['NAXIS1']; b=get(f'https://{B}.s3.amazonaws.com/{k}',f'bytes={o+(Y-n)*nx*4}-{o+(Y+n+1)*nx*4-1}')
    return np.frombuffer(b,'>f4').reshape(2*n+1,nx)[:,X-n:X+n+1].astype(float)
bs=[('HSC','BGSUB-MOSAIC-WISHES-G','g (Boden, 484 nm)'),('MEGACAM','BGSUB-MOSAIC-CFIS-R','r (Boden, 639 nm)'),('VIS','BGSUB-MOSAIC-VIS','VIS (Euclid, 734 nm)'),('GPC','BGSUB-MOSAIC-PANSTARRS-I','i (Boden, 753 nm)')]
ex_=[(16,'Beugungsstrahl\neines hellen Sterns'),(12,'Überlaufspalte\neines Sterns'),(22,'Spur, vermutlich\nSatellit')]
with ThreadPoolExecutor(6) as ex: I=list(ex.map(cut,[(i,b[0],b[1]) for i,_ in ex_ for b in bs]))
print('Bilder',round(time.time()-t0)); pd.to_pickle(I,C+'/gross.pkl')
apply_figure_style(sizes=(12,11,10)); fig,ax=plt.subplots(3,4,figsize=(10,8))
for m,(i,l) in enumerate(ex_):
    for n,b in enumerate(bs):
        d=I[4*m+n]; md=np.nanmedian(d); s=1.48*np.nanmedian(abs(d-md)); a=ax[m,n]; a.imshow(np.arcsinh((d-md)/s/3),origin='lower',cmap='gray_r',vmin=-.6,vmax=3.2,interpolation='antialiased'); a.set_xticks([]); a.set_yticks([]); a.add_patch(Circle((200,200),22,fill=False,ec='#D55E00',lw=1.6))
        if m==0: a.set_title(b[2])
        if n==0: a.set_ylabel(l)
        if n==0 and m==2: a.plot([20,120],[24,24],'k',lw=2); a.text(70,32,'10″',ha='center')
fig.subplots_adjust(.07,.01,.995,.95,.03,.03)
os.makedirs('spitze',exist_ok=True)
# Shows: Dieselben drei Himmelsstellen in vier Filtern: Bildtafel, Zeilen Ursache, Spalten Filter g, r, VIS, i. Der helle Streifen auf der Galaxie im Kreis liegt nur im r-Bild.
# Methods:
# 1. Drei Beispiele aus 24 zufällig gezogenen Quellen der Häufung, nach Deutlichkeit ausgewählt.
# 2. Ausschnitte von 40 Bogensekunden aus den Euclid-Q1-Mosaiken, hintergrundbereinigt.
# 3. Helligkeit umgekehrt dargestellt, je Bild auf sein eigenes Rauschen bezogen und bei hellen Stellen gestaucht.
fig.savefig('spitze/aufnahmen.png',dpi=200); print(check_figure(fig,'spitze/aufnahmen.png',final_width_in=10,min_pt=8)); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C Ga H J N0 _ a apply_figure_style ax c check_figure cols d dx dy e fig g goodness_arrow h i j k l m n o p panel_crops panel_letter q r render_check rv s set_frame w xyz z", back=0)

# ── cell 30 · succeeded ────────────────────────────────────────────
import os,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from astropy.io import ascii; from scipy.spatial import cKDTree
try: exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded"); apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); N0=pd.read_pickle(C+'/N0.pkl'); Ga=pd.read_csv(C+'/gaia15.csv'); p=N0.phz_phz_median.round(2); v=N0.phz_flux_vis_unif; rv=N0.phz_flux_r_ext_megacam_unif/v
sb=p.between(3.6,3.69)&(N0.phz_best_chi2>100); k=(p.between(3.4,3.59)|p.between(3.7,3.89))&(N0.phz_best_chi2<30)
O,Bl,Gr='#D55E00','#0072B2','#777777'; apply_figure_style(sizes=(12,11,10)); fig,ax=plt.subplots(1,3,figsize=(13,4.3))
a=ax[0]; cols=[('u_ext_megacam',371,'u'),('g_ext_hsc',484,'g'),('r_ext_megacam',639,'r'),('vis',734,'VIS'),('i_ext_panstarrs',753,'i'),('z_ext_hsc',890,'z'),('y',1082,'Y'),('j',1366,'J'),('h',1774,'H')]
for m,c,l in ((sb,O,'Häufung, passt zu\nkeiner Vorlage'),(k,Bl,'Nachbarn, passen')):
    y=[np.nanmedian(N0['phz_flux_'+q+'_unif'][m]/v[m]) for q,_,_ in cols]; a.plot([w for _,w,_ in cols],y,'o-',color=c,label=l); print(l.replace('\n',' '),int(m.sum()),np.round(y,2))
a.set_xscale('log'); a.set_xticks([371,484,639,890,1366,1774]); a.set_xticklabels(['u','g','r','z','J','H']); a.minorticks_off(); a.axvspan(540,574,color='#F0E442',alpha=.6,lw=0); a.text(557,3.33,'Lücke zwischen\nden Filtern g und r',ha='center',va='top'); a.set_ylim(0,3.4); a.set_xlabel('Filter, von blau nach infrarot'); a.set_ylabel('Helligkeit relativ zu Euclids VIS-Bild'); a.legend(loc='upper right',bbox_to_anchor=(1.0,.84),frameon=False); a.set_title('Nur das r-Bild strahlt')
a=ax[1]; e=np.arange(2.995,5.0,.05); a.stairs(np.histogram(p,e)[0],e,color=O,lw=1.8,label='alle'); a.stairs(np.histogram(p[~(rv>1.4)],e)[0],e,color=Bl,lw=1.8,label='ohne 1,9 % der Quellen\nmit zu hellem r-Wert'); a.set_xlabel('Entfernung laut Katalog (Rotverschiebung z)'); a.set_ylabel('Galaxien je 0,05'); a.legend(frameon=False,loc='upper right'); a.set_ylim(0); a.set_title('Ohne sie ist die Häufung weg')
a=ax[2]; d=N0[sb]; s=Ga[Ga.phot_g_mean_mag<10]; xyz=lambda r,q:np.stack([np.cos(np.radians(q))*np.cos(np.radians(r)),np.cos(np.radians(q))*np.sin(np.radians(r)),np.sin(np.radians(q))],1)
L=cKDTree(xyz(s.ra.values,s.dec.values)).query_ball_point(xyz(d.ra.values,d.dec.values),2*np.sin(np.radians(310/3600)/2)); i=np.repeat(np.arange(len(d)),[len(l) for l in L]); j=np.array([q for l in L for q in l],int); dy=(d.dec.values[i]-s.dec.values[j])*3600; dx=(d.ra.values[i]-s.ra.values[j])*3600*np.cos(np.radians(s.dec.values[j])); m=(abs(dx)<220)&(abs(dy)<220); print('Punkte',m.sum(),'Sterne',len(s))
a.plot(-dx[m],dy[m],'.',color=O,ms=4,alpha=.6,mew=0); a.plot(0,0,'*',color='k',ms=13); a.set_aspect('equal'); a.set_xlim(-220,220); a.set_ylim(-220,220); a.set_xticks([-200,-100,0,100,200]); a.set_yticks([-200,-100,0,100,200]); a.set_xlabel('Abstand vom Stern, Ost–West (″)'); a.set_ylabel('Abstand, Nord–Süd (″)'); a.set_title('Sie liegen im Kreuz um helle Sterne')
fig.tight_layout(w_pad=2); os.makedirs('spitze',exist_ok=True)
# Shows: Ursache der Häufung: drei Tafeln. Links Helligkeit je Filter, Median r 2,75 bei der Häufung, 1,07 bei allen Nachbarn. Mitte Zahl je Entfernung mit und ohne r-Ausreißer. Rechts Lage der Quellen um helle Sterne als Kreuz.
# Methods:
# 1. Euclid-Q1-Nordfeld, Galaxien heller als 24, ohne Warnmarke.
# 2. Links: Median der Helligkeit je Filter, geteilt durch VIS, Häufung mit schlechter Anpassung gegen Nachbarn mit guter.
# 3. Mitte: Entfernungen laut Katalog, einmal alle, einmal ohne Quellen mit r mehr als 1,4-mal so hell wie VIS.
# 4. Rechts: Lage der schlecht angepassten Quellen der Häufung zu jedem Gaia-Stern heller als 10 mag, alle Sterne übereinandergelegt.
fig.savefig('spitze/ursache.png',dpi=200); print(check_figure(fig,'spitze/ursache.png',final_width_in=13,min_pt=8)); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="Bl C Ga H J L N0 O S _ a apply_figure_style ax c check_figure cols d dx dy e fig g goodness_arrow gut h i j k l m o p panel_crops panel_letter q r render_check rv s sb set_frame v w xyz y z", back=0)

# ── cell 31 · succeeded ────────────────────────────────────────────
import os,numpy as np,pandas as pd,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.spatial import cKDTree
try: exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded"); apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); N0=pd.read_pickle(C+'/N0.pkl'); Ga=pd.read_csv(C+'/gaia15.csv'); p=N0.phz_phz_median.round(2); v=N0.phz_flux_vis_unif; rv=N0.phz_flux_r_ext_megacam_unif/v
sb=p.between(3.6,3.69)&(N0.phz_best_chi2>100); k=(p.between(3.4,3.59)|p.between(3.7,3.89))&(N0.phz_best_chi2<30)
S=p.between(3.6,3.69); print('S alle',S.sum(),'ohne r-Ausreisser',(S&~(rv>1.4)).sum(),'Anteil r/VIS>1.4 insgesamt',round((rv>1.4).mean(),4),'sb',sb.sum(),'k',k.sum())
O,Bl='#D55E00','#0072B2'; apply_figure_style(sizes=(12,11,10)); fig,ax=plt.subplots(1,3,figsize=(13,4.6))
a=ax[0]; cols=[('u_ext_megacam',371),('g_ext_hsc',484),('r_ext_megacam',639),('vis',734),('i_ext_panstarrs',753),('z_ext_hsc',890),('y',1082),('j',1366),('h',1774)]
for m,c,l in ((sb,O,'Häufung (passt zu keiner Vorlage)'),(k,Bl,'Nachbarn (passen gut)')):
    a.plot([w for _,w in cols],[np.nanmedian(N0['phz_flux_'+q+'_unif'][m]/v[m]) for q,_ in cols],'o-',color=c,label=l)
a.set_xscale('log'); a.set_xticks([371,484,639,890,1366,1774]); a.set_xticklabels(['u','g','r','z','J','H']); a.minorticks_off(); a.axvspan(540,574,color='#F0E442',alpha=.7,lw=0,label='Lücke zwischen den Filtern g und r'); a.set_ylim(0,4.3); a.set_xlabel('Filter, von blau nach infrarot'); a.set_ylabel('Helligkeit relativ zu Euclids VIS-Bild'); a.legend(loc='upper right',frameon=False); a.set_title('Nur das r-Bild strahlt')
a=ax[1]; e=np.arange(2.995,5.0,.05); a.stairs(np.histogram(p,e)[0],e,color=O,lw=1.8,label='alle'); a.stairs(np.histogram(p[~(rv>1.4)],e)[0],e,color=Bl,lw=1.8,label='ohne 1,9 % der Quellen\nmit zu hellem r-Wert'); a.set_xlabel('Entfernung laut Katalog (Rotverschiebung z)'); a.set_ylabel('Galaxien je 0,05'); a.legend(frameon=False,loc='upper right'); a.set_ylim(0); a.set_title('Ohne sie ist die Häufung weg')
a=ax[2]; d=N0[sb]; s=Ga[Ga.phot_g_mean_mag<10]; xyz=lambda r,q:np.stack([np.cos(np.radians(q))*np.cos(np.radians(r)),np.cos(np.radians(q))*np.sin(np.radians(r)),np.sin(np.radians(q))],1)
L=cKDTree(xyz(s.ra.values,s.dec.values)).query_ball_point(xyz(d.ra.values,d.dec.values),2*np.sin(np.radians(320/3600)/2)); i=np.repeat(np.arange(len(d)),[len(l) for l in L]); j=np.array([q for l in L for q in l],int); dy=(d.dec.values[i]-s.dec.values[j])*3600; dx=(d.ra.values[i]-s.ra.values[j])*3600*np.cos(np.radians(s.dec.values[j])); m=(abs(dx)<220)&(abs(dy)<220)
a.plot(-dx[m],dy[m],'.',color=O,ms=4,alpha=.6,mew=0); a.plot(0,0,'*',color='k',ms=13); a.set_aspect('equal'); a.set_xlim(-220,220); a.set_ylim(-220,220); a.set_xticks([-200,-100,0,100,200]); a.set_yticks([-200,-100,0,100,200]); a.set_xlabel('Ost–West-Abstand vom Stern (″)'); a.set_ylabel('Nord–Süd-Abstand (″)'); a.set_title('Sie liegen im Kreuz um helle Sterne')
fig.tight_layout(w_pad=2); os.makedirs('spitze',exist_ok=True)
# Shows: Ursache der Häufung, drei Tafeln: Helligkeit je Filter, Zahl je Entfernung, Lage um helle Sterne. Im r-Filter ist die Häufung im Median 2,75-mal so hell wie VIS, die Nachbarn 1,03-mal.
# Changed: Legende und Beschriftung der Filterlücke stehen frei, Achsentitel kürzer.
# Methods:
# 1. Euclid-Q1-Nordfeld, Galaxien heller als 24, ohne Warnmarke.
# 2. Links: Median der Helligkeit je Filter, geteilt durch VIS, Häufung mit schlechter Anpassung gegen Nachbarn mit guter.
# 3. Mitte: Entfernungen laut Katalog, einmal alle, einmal ohne Quellen mit r mehr als 1,4-mal so hell wie VIS.
# 4. Rechts: Lage der schlecht angepassten Quellen der Häufung zu jedem Gaia-Stern heller als 10 mag, alle Sterne übereinandergelegt.
fig.savefig('spitze/ursache.png',dpi=200); print(check_figure(fig,'spitze/ursache.png',final_width_in=13,min_pt=8)); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="D LITREV_DIR _helper _helper_files _plugins d f g i ok q r s", back=0)

# ── cell 32 · succeeded ────────────────────────────────────────────
import glob as _glob, os, pathlib
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
_helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-lit-review/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
_helper = pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found")
LITREV_DIR = str(_helper.parent)
exec(_helper.read_text())
ids=['2503.15306','2611.15987','2611.16602','2611.16533','2503.15305']
for q in arxiv_papers(ids=ids)['papers']: print(q['id'],'|',q['title'],'|',q['authors'][:3],'|',q['published'][:10],'|',q['journal_ref'],q['doi'],'|',(q['comment'] or '')[:90])
D=['10.48550/arXiv.'+i for i in ids]
for d,r in verify_dois(D).items(): print(d,r.get('ok'),r.get('title'),r.get('error'))

