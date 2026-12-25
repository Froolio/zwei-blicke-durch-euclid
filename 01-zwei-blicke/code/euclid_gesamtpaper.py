#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-23 23:29 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · succeeded ─────────────────────────────────────────────

import os, io, re, time, urllib.request, urllib.parse, numpy as np, pandas as pd
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); os.makedirs(C,exist_ok=True)
def get(url,rng=None):
    for t in range(5):
        try:
            r=urllib.request.Request(url,headers={'Range':rng} if rng else {})
            return urllib.request.urlopen(r,timeout=120).read()
        except Exception as ex:
            if t==4: raise
            time.sleep(1+t)
def lsd(b,pre):
    x=get(f'https://{b}.s3.amazonaws.com/?list-type=2&delimiter=/&prefix={pre}').decode()
    return re.findall(r'<CommonPrefixes><Prefix>([^<]*)',x), re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x), 'IsTruncated>true' in x
for b,p in [('nasa-irsa-euclid-dr1','contributed/dr1/'),('nasa-irsa-euclid-dr1','dr1/catalogs/SPE_PF_OUTPUT_CATALOG/'),('nasa-irsa-euclid-q1',''),('nasa-irsa-euclid-q1','contributed/q1/'),('nasa-irsa-euclid-q1','q1/'),('nasa-irsa-euclid-q1','q1/catalogs/'),('nasa-irsa-euclid-q1','q1/SIR_COMBINED_SPECTRA/'),('nasa-irsa-euclid-q1','q1/SIR_COMBINED_SPECTRA/102018211/')]:
    a,k,t=lsd(b,p); print(b,p,len(a),a[:12],len(k),k[:6],t)

# ── cell 2 · succeeded ─────────────────────────────────────────────

import pyarrow.parquet as pq
def ls(b,pre):
    out=[];tok=''
    while True:
        x=get(f'https://{b}.s3.amazonaws.com/?list-type=2&prefix={pre}'+(f'&continuation-token={urllib.parse.quote(tok)}' if tok else '')).decode()
        out+=[(k,int(s)) for k,s in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x)]
        m=re.search(r'<NextContinuationToken>([^<]*)',x)
        if not m: return out
        tok=m.group(1)
class RF(io.RawIOBase):
    def __init__(s,u,n): s.u,s.n,s.p=u,n,0
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def tell(s): return s.p
    def readinto(s,b):
        n=min(len(b),s.n-s.p)
        if n<=0: return 0
        d=get(s.u,f'bytes={s.p}-{s.p+n-1}'); b[:len(d)]=d; s.p+=len(d); return len(d)
op=lambda b,k,n: pq.ParquetFile(RF(f'https://{b}.s3.amazonaws.com/{k}',n),pre_buffer=False)
print(lsd('nasa-irsa-euclid-q1','q1/SIR/')[0][:5], len(lsd('nasa-irsa-euclid-q1','q1/SIR/')[0]))
p=lsd('nasa-irsa-euclid-q1','q1/SIR/')[0][0]; L=ls('nasa-irsa-euclid-q1',p); print(len(L),L[:8])
print(lsd('nasa-irsa-euclid-q1','contributed/q1/merged_objects/'),lsd('nasa-irsa-euclid-dr1','contributed/dr1/hats/'))
H=[x for x in ls('nasa-irsa-euclid-q1','contributed/q1/merged_objects/hats/euclid_q1_merged_objects-hats/') ]
print(len(H),[h for h in H if 'Npix' not in h[0]][:10],H[5])
f=op('nasa-irsa-euclid-q1',*[h for h in H if 'Npix' in h[0]][0]); n=f.schema_arrow.names; print(len(n)); print([c for c in n if re.search('spe_|spec|sir|path|hdu|tile',c,re.I)][:400])

# ── cell 3 · succeeded ─────────────────────────────────────────────

from astropy.io import fits
S=ls('nasa-irsa-euclid-q1','q1/SIR/'); s=np.array([x[1] for x in S]); print(len(S),s.sum()/1e9,'GB',np.percentile(s,[0,10,50,90,100])/1e6)
k=min([x for x in S if x[1]>5e6],key=lambda x:x[1]); b=get('https://nasa-irsa-euclid-q1.s3.amazonaws.com/'+k[0]); h=fits.open(io.BytesIO(b)); print(k,len(h)); 
for i in range(4): print(repr(h[i].header)[:2500]); print('----')
print([c for c in n if re.search('coord|^ra$|^dec$|object_id|halpha.*(flux_gf|snr_gf|central_wl_gf|flux_di|snr_di|qual)|point_like|spurious|det_quality|flux_vis_psf|flux_detection_total|flux_h_templfit|vis_to_h|phz_median|phz_90|classification',c)])
print([op('nasa-irsa-euclid-q1',*H[5]).metadata.num_row_groups, op('nasa-irsa-euclid-q1',*H[5]).metadata.num_rows])

# ── cell 4 · cancelled — left out: it did not succeed, so a re-run skips it ──

# ── cell 5 · cancelled — left out: it did not succeed, so a re-run skips it ──

# ── cell 6 · failed — left out: it did not succeed, so a re-run skips it ──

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

# ── Python restarted. Earlier variables are gone. This file is missing a cell that ran in this Python session. If you re-run the file, the cells below may give different results ──
__variables__(keep=0, names="S", back=0)

# ── cell 7 · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    S=ls(B,'q1/SIR/'); byt={}
    for k,s in S: byt.setdefault(int(k.split('/')[2]),[]).append((k,s))
except Exception:
    __import__("builtins").print("cell 7 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=7, names="C RF W a b f get i k ls n r rng s t t0", back=0)

# ── cell 8 · succeeded ─────────────────────────────────────────────

import os, io, re, time, urllib.request, urllib.parse, numpy as np, pandas as pd, pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); U='eingaben/'
def get(url,rng=None):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url,headers={'Range':rng} if rng else {}),timeout=25).read()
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
    def load(s,a,b): s.c.append((a,b,get(s.u,f'bytes={a}-{b-1}')))
    def readinto(s,b):
        n=min(len(b),s.n-s.p)
        if n<=0: return 0
        for a,e,d in s.c:
            if a<=s.p and s.p+n<=e: x=d[s.p-a:s.p-a+n]; break
        else: x=get(s.u,f'bytes={s.p}-{s.p+n-1}')
        b[:len(x)]=x; s.p+=len(x); return len(x)
def scan(a,box,cols,filt,tail):
    b,k,n=a; fo=RF(f'https://{b}.s3.amazonaws.com/{k}',n); fo.load(max(0,n-tail),n); f=pq.ParquetFile(fo,pre_buffer=False); md=f.metadata; g0=md.row_group(0); ix={g0.column(j).path_in_schema:j for j in range(md.num_columns)}; out=[]
    for i in range(md.num_row_groups):
        g=md.row_group(i); s=[g.column(ix[c]).statistics for c in ('ra','dec')]
        if all(x is not None and x.has_min_max for x in s) and (s[0].max<box[0] or s[0].min>box[1] or s[1].max<box[2] or s[1].min>box[3]): continue
        for c in cols:
            q=g.column(ix[c]); o=min(q.dictionary_page_offset or q.data_page_offset,q.data_page_offset); fo.load(o,o+q.total_compressed_size)
        d=f.read_row_group(i,columns=cols,use_threads=False).to_pandas(); out.append(d[filt(d)]); fo.c=fo.c[:1]
    return pd.concat(out) if out else None
bp=lambda k:(lambda m:int(m[2])//4**int(m[1]))(re.search(r'Norder=(\d+)/.*Npix=(\d+)',k))
eu=pd.read_csv(U+'Experiment-5.6/data/EXP-003',skipinitialspace=True); eu.columns=eu.columns.str.strip(); ids=set(eu.object_id)
t0=time.time()
q=[x for x in ls('nasa-irsa-euclid-q1','contributed/q1/merged_objects/hats/euclid_q1_merged_objects-hats/dataset/') if 'Npix' in x[1] and bp(x[1]) in (2,3)]
g=[x for x in ls('stpubdata','gaia/gaia_dr3/public/hats/gaia/') if 'Npix' in x[1] and bp(x[1]) in (2,3)]
print(len(q),len(g),time.time()-t0,flush=True)
with ThreadPoolExecutor(6) as ex: r=[x for x in ex.map(lambda a: scan(a,(255,285,60,72),['object_id','ra','dec','mer_spurious_flag'],lambda d:d.object_id.isin(ids),6_000_000),q) if x is not None]
W=pd.concat(r).drop_duplicates('object_id'); W.to_csv(C+'/warn.csv',index=False); print('Flags',len(W),'von',len(eu),time.time()-t0,flush=True)
with ThreadPoolExecutor(8) as ex: r=[x for x in ex.map(lambda a: scan(a,(257,282,61.9,70.1),['ra','dec','phot_g_mean_mag'],lambda d:(d.phot_g_mean_mag<12)&d.ra.between(257,282)&d.dec.between(61.9,70.1),400_000),g) if x is not None]
G=pd.concat(r).drop_duplicates(); G.to_csv(C+'/gaia.csv',index=False); print('Gaia',len(G),time.time()-t0)

# ── Back in the earlier Python, with its variables as cell 7 left them. This file is missing a cell that ran in this Python session. If you re-run the file, the cells below may give different results ──
__variables__(keep=0, names="F S TL W a byt cum gal i k nT one parse prim r rng s t0 tl want zc", back=7)

# ── cell 9 · succeeded ─────────────────────────────────────────────

_l=RF.load
def load(s,a,b): return _l(s,max(0,a),b)
RF.load=load
def sc2(i):
    try: return scan(H[i])
    except Exception as e: return repr(e)
n0=36; t0=time.time(); rest=[]
for i in range(n0,len(H)):
    x=sc2(i); rest.append(x); print(i,H[i][1],type(x).__name__ if not isinstance(x,str) else x,round(time.time()-t0),flush=True)
r+= [x for x in rest if isinstance(x,pd.DataFrame)]
M=pd.concat(r).sort_values('sep').drop_duplicates('desi').drop_duplicates('object_id').join(D[['z','deltachi2','spectype']],on='desi'); M.to_pickle(C+'/M.pkl')
print(len(H),len(M),M.spectype.value_counts().to_dict())
S=[x for x in ls(B,'q1/SIR/') if x[0].endswith('.fits') and 'COMBSPEC' in x[0]]; byt={}
for k,s in S: byt.setdefault(int(k.split('/')[2]),[]).append((k,s))
gal=M[(M.spectype=='GALAXY')].copy(); gal['tileid']=gal.tileid.astype(int); zc='z_galaxy_candidates_spe_z_rank0'
gal['A']=gal.z.between(.92,1.79); gal['C']=gal[zc].between(.9,1.8)&((gal[zc]-gal.z).abs()/(1+gal.z)>.01)
rng=np.random.default_rng(20261223); tl=rng.permutation(np.sort(gal.tileid.unique())); cum=np.cumsum([gal[(gal.tileid==t)].A.sum() for t in tl]); nT=int(np.searchsorted(cum,1500)+1); TL=tl[:nT]
W=gal[gal.tileid.isin(TL)&(gal.A|gal.C)]; F=[x for t in TL for x in byt.get(t,[])]
print('A gesamt',gal.A.sum(),'C gesamt',gal.C.sum(),len(tl),nT,'Kacheln; A',W.A.sum(),'C',W.C.sum(),'Dateien',len(F),sum(s for _,s in F)/1e9,'GB')

# ── cell 10 · succeeded ────────────────────────────────────────────

prim=fits.PrimaryHDU().header.tostring().encode()
def parse(b,o):
    e=b.find(b"_META  '",o+800); e=len(b) if e<0 else e//2880*2880
    with fits.open(io.BytesIO(prim+b[o:e])) as h:
        i=[j for j,x in enumerate(h) if isinstance(x,fits.BinTableHDU)]
        if not i: return None
        d=h[i[0]].data; return {c:np.array(d[c]).astype(float) for c in d.names},dict(h[i[0]].header),[y.header.get('EXTNAME') for y in h]
want=set(W.object_id.astype('int64'))
def one(a):
    b=get(f'https://{B}.s3.amazonaws.com/{a[0]}'); out={}
    for m in re.finditer(rb'OBJ_ID  = +(-?\d+)',b):
        i=int(m[1])
        if i in want and i not in out:
            r=parse(b,m.start()//2880*2880)
            if r: out[i]=r
    return out
t0=time.time(); SP={}
for a in F[:4]:
    r1=one(a); SP.update(r1); print(a[1],len(r1),round(time.time()-t0,1))
i,(d,hd,en)=next(iter(SP.items())); print(i,en,{c:(v.shape,v[0],v[250]) for c,v in d.items()}); print({k:v for k,v in hd.items() if k not in('COMMENT','HISTORY') and not k.startswith(('TTYPE','TFORM'))})

# ── cell 11 · succeeded ────────────────────────────────────────────

def parse(b,o):
    s=b[o:o+72000//2880*2880]
    with fits.open(io.BytesIO(prim+s),ignore_missing_end=True) as h:
        x=h[2]
        if not isinstance(x,fits.BinTableHDU) or 'COMBINED1D' not in x.header['EXTNAME']: return None
        d=x.data; return {c:np.array(d[c]).astype(np.float32) for c in d.names},{k:x.header.get(k) for k in('WMIN','BINWIDTH','FSCALE','EXPTIME','LSF_SIG')}
import warnings; warnings.simplefilter('ignore')
def one2(a):
    try: return one(a)
    except Exception as e: return repr(e)[:200]
t0=time.time(); SP={}; err=[]; dup=0
with ThreadPoolExecutor(10) as ex:
    for k,x in enumerate(ex.map(one2,F)):
        if isinstance(x,str): err.append((F[k][0],x))
        else: dup+=len(set(x)&set(SP)); SP={**x,**SP}
        if k%150==0: print(k,len(SP),round(time.time()-t0),flush=True)
pd.to_pickle(SP,C+'/SP.pkl'); W.to_pickle(C+'/W.pkl'); print(len(SP),'von',len(W),'Fehler',len(err),err[:3],'doppelt',dup,round(time.time()-t0))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=11, names="C G U W a b eu f g h i k n p q r s t x", back=0)

# ── cell 12 · succeeded ────────────────────────────────────────────

import os, json, numpy as np, pandas as pd
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); U='eingaben/'
eu=pd.read_csv(U+'Experiment-5.6/data/EXP-003',skipinitialspace=True); eu.columns=eu.columns.str.strip()
W=pd.read_csv(C+'/warn.csv'); G=pd.read_csv(C+'/gaia.csv')
def xyz(ra,dec):
    r,d=np.radians(np.asarray(ra,float)),np.radians(np.asarray(dec,float)); return np.c_[np.cos(d)*np.cos(r),np.cos(d)*np.sin(r),np.sin(d)]
ch=lambda a:2*np.sin(np.radians(a/3600)/2)
G=G[np.linalg.norm(xyz(G.ra,G.dec)-xyz([269.5],[66.0]),axis=1)<ch(4*3600)]
E=eu.merge(W[['object_id','mer_spurious_flag']],on='object_id'); o=E.object_id.astype('int64'); dec=(o%10**9)/1e7; ra=(o//10**9)/1e7
D=pd.read_csv(U+'Experiment-5.6/data/EXP-003_DESI_rilwhyfh74izel8d.txt',skipinitialspace=True); D.columns=D.columns.str.strip(); D['spectype']=D.spectype.str.strip()
D=D[D.deltachi2>40].sort_values('deltachi2',ascending=False).drop_duplicates('targetid')
X=xyz(ra,dec); T=cKDTree(X); inf=T.query(xyz(D.mean_fiber_ra,D.mean_fiber_dec))[0]<ch(180); f=(E.mer_spurious_flag==1).values
R=np.array([.5,1,2,3,4,5,7,10,15,20,30]); out={'n':len(E),'nflag0':int((~f).sum()),'gaia':len(G),'R':R.tolist()}
def prof(P,x):
    t=cKDTree(x); c=lambda ra,de:np.diff([t.query_ball_point(xyz(ra,de),ch(a),return_length=True).sum() for a in R])
    a,b=P.mean_fiber_ra,P.mean_fiber_dec
    s=np.mean([c(a+i*120/3600/np.cos(np.radians(b)),b+j*120/3600) for i,j in((1,0),(-1,0),(0,1),(0,-1))],axis=0); n=c(a,b); return n.tolist(),s.tolist(),(n/s).round(2).tolist()
for n,m in (('alle',np.ones(len(E),bool)),('flag0',~f)):
    for ty in ('STAR','GALAXY'): out[n+'_'+ty]=prof(D[inf&(D.spectype==ty).values],X[m]); print(n,ty,out[n+'_'+ty][2])
def ringe(x,dr=0,dd=0):
    z=np.zeros(len(x),bool)
    for a,b,r in ((-9,9,300),(9,10,180),(10,11,90),(11,12,45)):
        m=G[(G.phot_g_mean_mag>=a)&(G.phot_g_mean_mag<b)]; z|=cKDTree(xyz(m.ra+dr/3600/np.cos(np.radians(m.dec)),m.dec+dd/3600)).query(x)[0]<ch(r)
    return z
def klump(x):
    p=cKDTree(x).query_pairs(ch(10),output_type='ndarray'); l=connected_components(coo_matrix((np.ones(len(p)),(p[:,0],p[:,1])),shape=(len(x),)*2),directed=False)[1]; n=np.bincount(l); return n[l]>=5,int((n>=5).sum())
st=D[inf&(D.spectype=='STAR').values]
for n,m in (('alle',np.ones(len(E),bool)),('flag0',~f)):
    x=X[m]; z=ringe(x); k,nk=klump(x); d=cKDTree(xyz(st.mean_fiber_ra,st.mean_fiber_dec)).query(x)[0]<ch(10); p=E.phz_median[m].round(2)
    exr=np.mean([ringe(x,*q).sum() for q in ((600,0),(-600,0),(0,600),(0,-600))]); sp=p.between(3.6,3.69).sum(); ew=(p.between(3.4,3.59).sum()+p.between(3.7,3.89).sum())/4
    res=dict(N=int(m.sum()),ring=int(z.sum()),ring_erw=float(exr),desi10=int(d.sum()),klumpen=nk,kl_quellen=int(k.sum()),verd=int((z|d|k).sum()),spitze=int(sp),spitze_erw=float(ew)); out['bilanz_'+n]=res; print(n,res)
v=ringe(X)|klump(X)[0]|(cKDTree(xyz(st.mean_fiber_ra,st.mean_fiber_dec)).query(X)[0]<ch(10)); print('flag in verd/unauff',f[v].mean(),f[~v].mean())
h,e=np.histogram(E.phz_median,np.arange(3,6.01,.05)); h0,_=np.histogram(E.phz_median[~f],e); out['hz']=[e.tolist(),h.tolist(),h0.tolist()]
c=pd.read_csv(U+'Experiment-5.5/data/Experiment-A_Katalog.csv'); c['vis']=-2.5*np.log10(c.flux_detection_total.where(c.flux_detection_total>0))+23.9
ok=c.vis.notna()&~(c.spurious_prob>=.7); g=ok&~(c.point_like_prob>.5); t=c.point_like_prob.notna()
b=np.arange(16,28.01,.5); zb=np.arange(0,6.01,.2)
def steig(m): n,_=np.histogram(m,b); x=(b[1:]+b[:-1])/2; w=(x>=20)&(x<=24); return round(float(np.polyfit(x[w],np.log10(n[w]),1)[0]),3)
for n,s in (('alle',g),('vis',g&t),('nir',g&~t)): out['feld_'+n]=[np.histogram(c.vis[s],b)[0].tolist(),np.histogram(c.phz_median[s],zb)[0].tolist()]; print(n,s.sum(),steig(c.vis[s]),c.phz_median[s].median(),(c.phz_median[s]>1).mean())
print('Dichte je deg2',g.sum()/.19635,'Sterne',(ok&(c.point_like_prob>.5)).sum())
json.dump(out,open(C+'/teil1.json','w'))

# ── Back in the earlier Python, with its variables as cell 11 left them. This file is missing a cell that ran in this Python session. If you re-run the file, the cells below may give different results ──
__variables__(keep=0, names="F M S SP TL W _ _l a byt cum dup err ex gal i k load n0 nT ok one one2 parse prim r r1 rest rng s sc2 st t0 tl v want warnings x zc", back=11)

# ── cell 13 · succeeded ────────────────────────────────────────────

HA=.65646; LIN=np.array([.48627,.49603,.50082,.58772,.63021,.67183,.90711,.95332,1.08332,.37287])
def lies(r):
    d,h=r; m=d['MASK'].astype(int) if 'MASK' in d else d['QUALITY'].astype(int)*0; s=d['SIGNAL'].astype(float); v=d['VAR'].astype(float) if 'VAR' in d else d['UNCERTAINTY'].astype(float)**2
    return dict(wl=d['WAVELENGTH']/1e4,sig=s*(h['FSCALE']/1e-16),err=np.sqrt(np.clip(v,0,None))*(h['FSCALE']/1e-16),gut=(m%2==0)&(m<64)&np.isfinite(s))
def test(d,lam,add=None):   # linientest aus euclid_analyse.py, dazu Fehler im Fenster (1e-16) wie im Gutachten 5.6
    fw=lam/380; a=np.abs(d['wl']-lam); k=(a<=fw)&d['gut']; b=d['gut']&(a>1.5*fw)&(a<6*fw)
    if k.sum()==0 or b.sum()<3: return (np.nan,np.nan,0)
    s=d['sig'] if add is None else d['sig']+add/(np.sqrt(2*np.pi)*fw/2.3548*1e4)*np.exp(-.5*((d['wl']-lam)/(fw/2.3548))**2)
    c=np.median(s[b]); st=1.4826*np.median(np.abs(s[b]-c)); e=d['err'][k]
    if not(np.all(np.isfinite(e))&np.all(e>0)): e=np.full(k.sum(),st)
    e=np.sqrt(e**2+st**2); return float((s[k]-c).sum()/np.sqrt((e**2).sum())),float(np.sqrt((e**2).sum())*13.4),int(k.sum())
x0=next(iter(SP.values())); print(x0[0].keys(),x0[1])
rng=np.random.default_rng(6); W=W.reset_index(drop=True); fl='lines_spe_line_flux_gf_rank0_halpha'; zA=W.z[W.A].values; rows=[]; inj=[]
for _,g in W.iterrows():
    i=int(g.object_id)
    if i not in SP: continue
    d=lies(SP[i]); ng=int(d['gut'].sum())
    if ng<300: continue
    q=dict(id=i,z=g.z,zs=g[zc],P=g['z_galaxy_candidates_spe_z_prob_rank0'],A=g.A,C=g.C,F=g[fl]/1e-16,sncat=g['lines_spe_line_snr_gf_rank0_halpha'],phz=g.phz_phz_median,ng=ng,ps=g.mer_point_like_prob)
    tr=lambda l:HA*(1+l)
    if g.A: q['sA'],q['eA'],_=test(d,tr(g.z))
    if g.C: q['sC'],q['eC'],_=test(d,tr(g[zc])); q['nahC']=bool((np.abs(LIN*(1+g.z)-tr(g[zc]))<3*tr(g[zc])/380).any()); q['nahHa']=bool(abs(tr(g.z)-tr(g[zc]))<3*tr(g[zc])/380)
    if g.A:
        for zf in rng.choice(zA,40):
            l=tr(zf); fw=l/380
            if abs(l-tr(g.z))>6*fw and (np.abs(LIN*(1+g.z)-l)>3*fw).all(): q['zB']=zf; q['sB'],q['eB'],_=test(d,l); break
        for w in (3,5,7,10,15,20,30):
            for l in rng.uniform(1.26,1.84,40):
                fw=l/380
                if abs(l-tr(g.z))>6*fw and (np.abs(LIN*(1+g.z)-l)>3*fw).all():
                    s0,e0,n0=test(d,l)
                    if np.isfinite(e0): s1,_,_=test(d,l,w*e0); inj.append((w,s0,s1)); break
    rows.append(q)
R=pd.DataFrame(rows); I=pd.DataFrame(inj,columns=['w','s0','s1']); R.to_pickle(C+'/R.pkl'); I.to_pickle(C+'/I.pkl')
from scipy.stats import beta
def ci(k,n): return f"{k}/{n} = {100*k/n:.1f} % [{100*beta.ppf(.025,k,n-k+1) if k else 0:.1f}; {100*beta.ppf(.975,k+1,n-k) if k<n else 100:.1f}]"
P=lambda s:ci(int((s.dropna()>=5).sum()),len(s.dropna()))
print('Spektren',len(SP),'mit >=300 Pixeln',len(R),'A',R.A.sum(),'C',R.C.sum())
print('A bestanden',P(R.sA)); print('B K1',P(R.sB)); print('C K2',P(R.sC),'| ohne Naehe zu echten Linien',P(R.sC[(R.nahC==False)&(R.nahHa==False)]),'| P>.99',P(R.sC[R.P>.99]))
print('D K3',{w:P(x.s1) for w,x in I.groupby('w')},'ohne Einsatz',P(I.s0))
R['ok']=(R.zs-R.z).abs()/(1+R.z)<.003; R['xA']=R.F/R.eA; R['xC']=R.F/R.eC
a=R[R.A&R.ok]; print('Katalog richtig',len(a),'A bestanden',P(a.sA)); print('K4 erw>=10',P(a.sA[a.xA>=10]),'erw 5-10',P(a.sA[a.xA.between(5,10)]),'erw<5',P(a.sA[a.xA<5]))
c=R[R.C]; print('C nach erw',P(c.sC[c.xC>=10]),P(c.sC[c.xC.between(5,10)]),P(c.sC[c.xC<5]))
print(R[['F','eA','xA','xC','sncat']].describe().round(2))

# ── cell 14 · succeeded ────────────────────────────────────────────

b=a[(a.xA>=10)].copy(); b['snr_ratio']=b.sA/b.xA; print(b[['id','z','zs','P','F','sncat','ng','sA','xA','eA','ps']].sort_values('sA').round(4).to_string())
fw=M.set_index('object_id')['lines_spe_line_fwhm_gf_rank0_halpha']; b['fw']=b.id.map(fw); print(b[['fw','sA','xA']].sort_values('sA').round(2).T.to_string())
sn='lines_spe_line_snr_gf_rank0_halpha'; pz='z_galaxy_candidates_spe_z_prob_rank0'
print('Katalog-S/N, Verteilung',M[sn].describe(percentiles=[.5,.9,.99,.999]).round(2).to_dict())
for nm,m in (('alle DESI-Typen',M),('nur Galaxien',M[M.spectype=='GALAXY'])):
    m=m[m[zc].between(.9,1.8)&(m[fl]>0)&(m[sn]>0)]; ok=(m[zc]-m.z).abs()/(1+m.z)<.003; ok&=m.spectype!='STAR'
    print(nm,len(m)); 
    for lo,hi in ((0,3),(3,5),(5,10),(10,20),(5,20),(20,50),(50,1e9)):
        s=m[sn].between(lo,hi,inclusive='left'); n_=int(s.sum()); print('  S/N',lo,hi,ci(int((ok&s).sum()),n_) if n_ else '-')
c=R[R.C&(R.F>0)]; print('C mit gemessener Linie',len(c))
for lo,hi in ((0,3),(3,5),(5,10),(10,1e9)): print(lo,hi,P(c.sC[c.sncat.between(lo,hi,inclusive='left')]))
a2=a[a.F>0]
for lo,hi in ((0,3),(3,5),(5,10),(10,1e9)): print('A richtig',lo,hi,P(a2.sA[a2.sncat.between(lo,hi,inclusive='left')]))

# ── cell 15 · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    m=M[M[zc].between(.9,1.8)&(M[fl]>0)&(M[sn]>=50)]; print(m[['spectype','z',zc,pz,sn,'mer_point_like_prob','ra','dec']].sort_values(sn).round(3).to_string())
    t0=time.time()
    for a_ in (byt[int(TL[0])][3],byt[int(TL[1])][5],byt[int(tl[60])][2]):
        b_=get(f'https://{B}.s3.amazonaws.com/{a_[0]}'); I_=[(int(x[1]),x.start()) for x in re.finditer(rb'OBJ_ID  = +(-?\d+)',b_)]; v=np.array([i for i,_ in I_]); dd=np.diff(v); gap=np.diff([o for _,o in I_])
        print(a_[0][-60:],len(v),'aufsteigend',(dd>0).mean(),'min/max',v.min(),v.max(),'Abstand kB',np.percentile(gap,[5,50,100])/1e3,v[:3],round(time.time()-t0,1))
except Exception:
    __import__("builtins").print("cell 15 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 16 · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    t0=time.time()
    print([len(byt[int(t)]) for t in TL])
except Exception:
    __import__("builtins").print("cell 16 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 17 · succeeded ────────────────────────────────────────────

t0=time.time()
print({int(t):len(byt.get(int(t),[])) for t in tl})
for a_ in [byt[int(TL[0])][-1],byt[int(TL[1])][-1]]:
    b_=get(f'https://{B}.s3.amazonaws.com/{a_[0]}'); I_=[(int(x[1]),x.start()) for x in re.finditer(rb'OBJ_ID  = +(-?\d+)',b_)]; v=np.array([i for i,_ in I_]); dd=np.diff(v); gap=np.diff([o for _,o in I_])
    print(a_[0][-60:],len(v),'aufsteigend',(dd>0).mean(),'min/max',v.min(),v.max(),'Abstand kB',np.percentile(gap,[5,50,100])/1e3,v[:3],round(time.time()-t0,1))
hi=M[M[zc].between(.9,1.8)&(M[fl]>0)&(M[sn]>=10)].copy(); hi['tileid']=hi.tileid.astype(int); hi['ok']=((hi[zc]-hi.z).abs()/(1+hi.z)<.003)&(hi.spectype!='STAR'); hi['neu']=~hi.tileid.isin(TL)
print(hi.groupby(['neu','ok','spectype']).size()); print(sum(s for t in tl[nT:] for _,s in byt.get(int(t),[]))/1e9,'GB')

# ── cell 18 · succeeded ────────────────────────────────────────────

t0=time.time(); hn=hi[hi.neu].copy(); need=hn.groupby('tileid').object_id.apply(lambda x:np.sort(x.astype('int64').values)).to_dict()
FF=[(k,s,t) for t in need for k,s in byt.get(t,[])]
def ends(a):
    k,s,t=a; u=f'https://{B}.s3.amazonaws.com/{k}'
    try:
        h_=re.findall(rb'OBJ_ID  = +(-?\d+)',get(u,'bytes=0-40000')); 
        if not h_: return None
        z_=[]; w=400_000
        while not z_ and w<=s*4: z_=re.findall(rb'OBJ_ID  = +(-?\d+)',get(u,f'bytes={max(0,s-w)}-{s-1}')); w*=4
        return k,s,t,int(h_[0]),int(z_[-1]) if z_ else 9e18
    except Exception as e: return (k,s,t,-9e18,9e18)
with ThreadPoolExecutor(48) as ex: en=[x for x in ex.map(ends,FF) if x]
F2=[(k,s) for k,s,t,a0,a1 in en if ((need[t]>=a0)&(need[t]<=a1)).any()]
print(len(hn),len(FF),len(en),'Kandidatendateien',len(F2),sum(s for _,s in F2)/1e9,'GB',round(time.time()-t0))

# ── cell 19 · von Hand ergaenzt am 24.12.2026 ──
# Diese Zelle erzeugt die Stichprobe von EXP-006b (R2.pkl). Der Export hatte sie ausgelassen, weil ihre letzte Zeile
# (Aufschluesselung, Teilung durch null in einer leeren Klasse) abbrach. Alles davor lief durch. Die Zeile ist auskommentiert.

W2=hn.reset_index(drop=True); want=set(W2.object_id.astype('int64')); SP2={}; t0=time.time()
def one3(a):
    try: 
        b=get(f'https://{B}.s3.amazonaws.com/{a[0]}'); out={}
        for m in re.finditer(rb'OBJ_ID  = +(-?\d+)',b):
            i=int(m[1])
            if i in want and i not in out:
                r=parse(b,m.start()//2880*2880)
                if r: out[i]=r
        return out
    except Exception as e: return repr(e)[:150]
er=[]
with ThreadPoolExecutor(10) as ex:
    for k,x in enumerate(ex.map(one3,F2)):
        if isinstance(x,str): er.append(x)
        else: SP2={**x,**SP2}
        if k%100==0: print(k,len(SP2),round(time.time()-t0),flush=True)
pd.to_pickle(SP2,C+'/SP2.pkl'); W2.to_pickle(C+'/W2.pkl'); print(len(SP2),'von',len(W2),'Fehler',len(er),er[:2],round(time.time()-t0))
r2=[]
for _,g in W2.iterrows():
    i=int(g.object_id)
    if i not in SP2: continue
    d=lies(SP2[i]); ng=int(d['gut'].sum())
    if ng<300: continue
    s,e,_=test(d,HA*(1+g[zc])); st=g.spectype=='STAR'; dz=abs(g[zc]-g.z)/(1+g.z)
    r2.append(dict(id=i,typ=g.spectype,z=g.z,zs=g[zc],P=g[pz],F=g[fl]/1e-16,sncat=g[sn],s=s,e=e,ng=ng,ps=g.mer_point_like_prob,phz=g.phz_phz_median,det=g.mer_flux_detection_total,h=g.mer_flux_detection_total*g.mer_flux_h_templfit/g.mer_flux_vis_to_h_templfit,falsch=st or dz>.01,richtig=(not st) and dz<.003))
R2=pd.DataFrame(r2); R2.to_pickle(C+'/R2.pkl'); print(len(R2),R2.falsch.sum(),R2.richtig.sum())
print('K6 falsch bestanden',P(R2.s[R2.falsch])); print('K7 richtig bestanden',P(R2.s[R2.richtig]))
print({t:(P(x.s[x.falsch]),P(x.s[x.richtig])) for t,x in R2.groupby('typ')})
# for lo,hi_ in ((10,20),(20,50),(50,1e9)): x=R2[R2.sncat.between(lo,hi_,inclusive='left')]; print(lo,P(x.s[x.falsch]),P(x.s[x.richtig]))


# ── cell 20 · failed — left out: it did not succeed, so a re-run skips it ──

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C R a b c e f fw g h k m p q s t w x z", back=0)

# ── cell 21 · succeeded ────────────────────────────────────────────

import glob, os, json, numpy as np, warnings; warnings.simplefilter('ignore')
from astropy.table import Table; from scipy.optimize import curve_fit
from astropy.cosmology import Planck18
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); p=glob.glob('eingaben/Experiment-5.5/data/*_3654.xml')[0]
t=Table.read(p); print(t.colnames,len(t)); m=np.asarray(t['MASK']).astype(int); w=np.asarray(t['WAVELENGTH'],float); s=np.asarray(t['SIGNAL'],float); e=np.asarray(t['UNCERTAINTY'],float); g=(m%2==0)&(m<64)&np.isfinite(s)
print(w[:2],np.nanmedian(s),np.nanmedian(e),g.sum())
np.savez(C+'/k4.npz',w=w,s=s,e=e,g=g)
sc=np.nanmedian(abs(s[g]))
s=s/sc; e=e/sc
lor=lambda x,a,mu,h,c0,c1:c0+c1*(x-mu)/1000+a/(1+((x-mu)/h)**2)
ga=lambda x,a,mu,h,c0,c1:c0+c1*(x-mu)/1000+a*np.exp(-.5*((x-mu)/h)**2)
def fit(f,c,hw,p0):
    k=g&(abs(w-c)<hw); q,cv=curve_fit(f,w[k],s[k],p0=p0,sigma=e[k],absolute_sigma=True,maxfev=20000); return q,np.sqrt(np.diag(cv)),(((s[k]-f(w[k],*q))/e[k])**2).sum()/(k.sum()-5)
a,ea,c1=fit(lor,17935,450,[2,17935,50,1,0]); b,eb,c2=fit(ga,17935,450,[2,17935,50,1,0]); h,eh,c3=fit(ga,13283,230,[1,13283,50,1,0])
fw=2*abs(a[2])
print('Ha Lorentz z',a[1]/6564.61-1,ea[1]/6564.61,'chi2r',c1,'FWHM A',fw,'km/s roh',fw/a[1]*299792,'R=380-600 korr',[np.sqrt(max(fw**2-(a[1]/R)**2,0))/a[1]*299792 for R in(380,500,600)]); print('Ha Gauss z',b[1]/6564.61-1,'chi2r',c2,'FWHM km/s',2.355*abs(b[2])/b[1]*299792); print('Hb z',h[1]/4862.68-1,eh[1]/4862.68,'chi2r',c3,'Verhaeltnis',a[1]/h[1],b[1]/h[1],6564.61/4862.68, 'Hb-Amp/Fehler',h[0]/eh[0],'Ha',a[0]/ea[0])
print('Rueckblick',{z:round(float(Planck18.lookback_time(z).value),2) for z in (.36,.85,1.27,1.732,3,3.64,1.9)},'Alter',Planck18.age(0).value); json.dump(dict(lor=a.tolist(),hb=h.tolist(),sc=float(sc)),open(C+'/k4fit.json','w'))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C D F G H L R T a b c d e f g k l lor ls m n o q s sc t v w x z", back=0)

# ── cell 22 · succeeded ────────────────────────────────────────────

import os, json, glob, numpy as np, matplotlib.pyplot as plt, warnings; warnings.simplefilter('ignore')
from astropy.table import Table; from astropy.cosmology import Planck18
try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
apply_figure_style(sizes=(10,9,8.5))
B,O,G,T='#1F5FA8','#C8590A','#6B6B6B','#222222'
C=os.environ['CS_WORKDIR']+'/.cache/'; d=json.load(open(C+'teil1.json')); lb=lambda z: float(Planck18.lookback_time(z).value)
de=lambda x,n=0: f'{x:.{n}f}'.replace('.',',')
os.makedirs('abb',exist_ok=True)
# ---- Abb. 1
# Shows: abb1_lineal.png: Zeitstrahl der Lichtlaufzeit in Milliarden Jahren mit beiden Euclid-Experimenten, Quasar K4 und Vergleichsmarken; das Licht von K4 war 10,0 Milliarden Jahre unterwegs.
# Methods: abb1_lineal.png
# 1. Rotverschiebungen aus den beiden Experimenten und dem eigenen Fit an K4 übernommen.
# 2. Mit dem Modell Planck 2018 in Lichtlaufzeit umgerechnet.
# 3. Bereich, in dem die Hα-Linie ins Spektrum fällt, für z 0,9 bis 1,8 eingetragen.
fig,ax=plt.subplots(figsize=(6.5,3.3)); ax.set(xlim=(-.3,14.3),ylim=(-2.6,3.3)); ax.set_yticks([]); 
for s in('left','right','top'): ax.spines[s].set_visible(False)
ax.plot([0,Planck18.age(0).value],[0,0],color=T,lw=2.5,solid_capstyle='butt',zorder=2)
ax.fill_between([lb(.9),lb(1.8)],-.28,.28,color=B,alpha=.25,lw=0,zorder=1); ax.fill_between([lb(3),lb(6)],-.28,.28,color=O,alpha=.3,lw=0,zorder=1)
def mk(x,txt,y,c,m='o',ha='center',dx=0): ax.plot([x,x],[0,y],color=c,lw=.9,zorder=1); ax.plot(x,0,m,color=c,ms=7,mec='white',zorder=3); ax.text(x+dx,y+(.12 if y>0 else -.12),txt,ha=ha,va='bottom' if y>0 else 'top',color=c)
mk(0,'heute',.6,T,ha='left',dx=-.15); mk(4.57,'Sonne und Erde\nentstehen',.6,T); mk(Planck18.age(0).value,'Urknall',.6,T,ha='right',dx=.35)
mk(lb(1.27),'mittlere Galaxie\nim ersten Feld',.6,B,ha='right',dx=.45); mk(lb(1.7322),'Quasar K4',2.0,B,'*'); mk(lb(3.64),'verdächtige Häufung\nim zweiten Feld',1.2,O,'D')
ax.text((lb(.9)+lb(1.8))/2,-.5,'Hier kann Euclid die rote\nWasserstofflinie sehen',ha='center',va='top',color=B); ax.text(12.15,-1.55,'„sehr ferne“ Galaxien\ndes zweiten Experiments',ha='center',va='top',color=O); ax.plot([12.15,12.15],[-.3,-1.45],color=O,lw=.9)
ax.set_xlabel('So lange war das Licht unterwegs (Milliarden Jahre)'); ax.set_xticks(range(0,15,2))
fig.savefig('abb/abb1_lineal.png'); check_figure(fig,'abb/abb1_lineal.png',final_width_in=6.5,min_pt=8); plt.close(fig)
print({z:round(lb(z),2) for z in(.9,1.8,3,6,1.7322)})
# ---- Abb. 2
# Shows: abb2_feld.png: zwei Histogramme, links Zahl nach Helligkeit, rechts Anteil nach Rotverschiebung, je für auch im sichtbaren Licht und nur im Infrarot gefundene Quellen; Median der Rotverschiebung 1,27 gegen 1,66.
# Methods: abb2_feld.png
# 1. Quellen des ersten Experiments mit dessen Qualitätsschnitt, Sterne nach Katalog entfernt.
# 2. Getrennt danach, ob der Katalog einen Sterntest im sichtbaren Licht enthält.
# 3. Links Zahl je halbe Größenklasse, rechts Anteil je Gruppe in Schritten von 0,2.
fig,(a,b)=plt.subplots(1,2,figsize=(6.5,3),layout='constrained'); v,n=d['feld_vis'],d['feld_nir']; m=np.arange(16,28.01,.5); z=np.arange(0,6.01,.2)
for q,c,l,ls in((v,B,'auch im sichtbaren Licht','-'),(n,O,'nur im Infrarot','--')):
    a.stairs(np.array(q[0])/1000,m,color=c,lw=2,ls=ls,label=l); a.stairs(np.array(q[0])/1000,m,color=c,alpha=.12,fill=True); y=np.array(q[1])/sum(q[1])*100; b.stairs(y,z,color=c,lw=2,ls=ls); b.stairs(y,z,color=c,alpha=.12,fill=True)
a.set(xlabel='Helligkeit (Größenklassen, rechts = schwächer)',ylabel='Quellen je halbe Größenklasse (Tausend)',xlim=(16,28),ylim=(0,12)); b.set(xlabel='Rotverschiebung z',ylabel='Anteil der Gruppe (%)',xlim=(0,6),ylim=(0,15))
b.text(1.75,11.2,'Median 1,27',color=B); b.text(2.3,9.6,'Median 1,66',color=O); a.legend(loc='upper left'); panel_letter(a,'a'); panel_letter(b,'b')
fig.savefig('abb/abb2_feld.png'); check_figure(fig,'abb/abb2_feld.png',final_width_in=6.5,min_pt=8); plt.close(fig)
# ---- Abb. 3
k=dict(np.load(C+'k4.npz')); f=json.load(open(C+'k4fit.json')); t=Table.read(glob.glob('eingaben/Experiment-5.5/data/*_105.xml')[0]); mk1=np.asarray(t['MASK']).astype(int)
k1=dict(w=np.asarray(t['WAVELENGTH'],float),s=np.asarray(t['SIGNAL'],float),g=(mk1%2==0)&(mk1<64))
print('K1 median',np.nanmedian(k1['s'][k1['g']]),np.nanstd(k1['s'][k1['g']]),t['SIGNAL'].unit,k1['g'].sum())
# Shows: abb3_quasar.png: zwei Spektren, Helligkeit gegen Wellenlänge; oben K4 mit Hβ und Hα am erwarteten Ort, unten K1, wo die im Katalog behauptete Linie fehlt.
# Methods: abb3_quasar.png
# 1. Euclid-Spektren aus dem Archiv, vom Archiv als schlecht markierte Bildpunkte weggelassen.
# 2. Oben Hα (Lorentz-Profil) und Hβ (Gauß-Profil) getrennt angepasst.
# 3. Unten gestrichelt die Linie, wie sie nach dem Linienfluss im Katalog aussehen müsste.
fig,(a,b)=plt.subplots(2,1,figsize=(6.5,4.6),layout='constrained',sharex=True)
for ax,q in((a,k),(b,k1)): y=np.where(q['g'],q['s'],np.nan)*10; ax.plot(q['w']/1e4,y,color=G,lw=1,drawstyle='steps-mid')
L=f['lor']; x=np.linspace(17485,18385,400); a.plot(x/1e4,10*f['sc']*(L[3]+L[4]*(x-L[1])/1000+L[0]/(1+((x-L[1])/L[2])**2)),color=B,lw=2)
H=f['hb']; x=np.linspace(13053,13513,300); a.plot(x/1e4,10*f['sc']*(H[3]+H[4]*(x-H[1])/1000+H[0]*np.exp(-.5*((x-H[1])/H[2])**2)),color=B,lw=2)
a.set_ylim(0,4.6); a.text(1.7935-.012,3.9,'Hα',color=B,ha='right'); a.text(1.328,2.1,'Hβ',color=B,ha='center'); a.set_title('K4: zwei Wasserstofflinien, beide am erwarteten Platz')
lam=6564.6*2.3484377861; F=78.84/10; sg=lam/380/2.355; x=np.linspace(lam-300,lam+300,400); base=np.nanmedian(k1['s'][k1['g']])*10; pk=78.84/(sg*np.sqrt(2*np.pi)); print('erwartete Spitze 1e-16',pk,'lam',lam)
b.plot(x/1e4,base+10*pk*np.exp(-.5*((x-lam)/sg)**2),color=O,lw=1.8,ls='--'); b.text(lam/1e4+.01,base+7*pk,'So müsste die Linie\nlaut Katalog aussehen',color=O,va='center'); b.set_title('K1: Die Linie aus dem Katalog fehlt'); b.set_xlabel('Wellenlänge (µm)'); b.set_xlim(1.19,1.905)
fig.supylabel('Helligkeit (10$^{-17}$ erg s$^{-1}$ cm$^{-2}$ Å$^{-1}$)',fontsize=10)
fig.savefig('abb/abb3_quasar.png'); check_figure(fig,'abb/abb3_quasar.png',final_width_in=6.5,min_pt=8); plt.close(fig)
# ---- Abb. 4
# Shows: abb4_halo.png: links Dichte angeblich ferner Quellen gegen Abstand, um Sterne mit und ohne Warnfilter und um Galaxien; rechts Histogramm der Rotverschiebungen; um Sterne bis 26-fach, mit Filter bis 20-fach.
# Methods: abb4_halo.png
# 1. Quellen des zweiten Experiments mit z über 3 und heller als Größenklasse 24.
# 2. Links Zahl in Ringen um DESI-Sterne und DESI-Galaxien, geteilt durch die Zahl um verschobene Zufallsorte.
# 3. Gefiltert heißt: nur Quellen mit spurious_flag gleich 0.
# 4. Rechts Zahl je Schritt von 0,05 in der Rotverschiebung.
R=np.array(d['R']); mid=(R[1:]+R[:-1])/2
fig,(a,b)=plt.subplots(1,2,figsize=(6.5,3.1),layout='constrained')
for key,c,mm,l,ls in(('alle_STAR',O,'o','um Sterne, alle','-'),('flag0_STAR',O,'s','um Sterne, ohne Quellen mit Warnung','--'),('alle_GALAXY',B,'^','um Galaxien, alle','-')): a.plot(mid,d[key][2],color=c,marker=mm,ls=ls,ms=5,lw=1.6,mfc='white' if ls=='--' else c,label=l)
a.axhline(1,color=G,lw=.8,ls=':'); a.set(xscale='log',xlabel='Abstand (Bogensekunden)',ylabel='Dichte, verglichen mit dem Zufall',ylim=(-.8,39),xlim=(.65,30)); a.set_xticks([1,2,5,10,20],['1','2','5','10','20']); a.minorticks_off(); a.legend(loc='upper left')
e=np.array(d['hz'][0]); b.stairs(d['hz'][1],e,color=O,lw=1.8,label='alle'); b.stairs(d['hz'][2],e,color=O,lw=1.4,ls='--',label='ohne Quellen mit Warnung'); b.stairs(d['hz'][2],e,color=O,alpha=.15,fill=True)
b.set(xlabel='angebliche Rotverschiebung z',ylabel='Quellen je Schritt von 0,05',xlim=(3,6),ylim=(0,3500)); b.text(3.76,2450,'Spitze bei z ≈ 3,64',color=T); b.legend(loc='upper right'); panel_letter(a,'a'); panel_letter(b,'b')
fig.savefig('abb/abb4_halo.png'); check_figure(fig,'abb/abb4_halo.png',final_width_in=6.5,min_pt=8); plt.close(fig)
print(os.getcwd())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C D E G H L O R T a apply_figure_style ax b base c check_figure d e f fig g goodness_arrow k k1 key l lam lb lor ls m mid mk mk1 mm n o panel_crops panel_letter pk q render_check s sc set_frame sg t v w x y z", back=0)

# ── cell 23 · succeeded ────────────────────────────────────────────

import os, json, glob, numpy as np, matplotlib.pyplot as plt, warnings; warnings.simplefilter('ignore')
from astropy.table import Table; from astropy.cosmology import Planck18
try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
apply_figure_style(sizes=(10,9,8.5))
B,O,G,T='#1F5FA8','#C8590A','#6B6B6B','#222222'
C=os.environ['CS_WORKDIR']+'/.cache/'; d=json.load(open(C+'teil1.json')); lb=lambda z: float(Planck18.lookback_time(z).value)
# Shows: abb1_lineal.png: Zeitstrahl der Lichtlaufzeit in Milliarden Jahren mit beiden Euclid-Experimenten, Quasar K4 und Vergleichsmarken; das Licht von K4 war 10,0 Milliarden Jahre unterwegs.
# Changed: abb1_lineal.png: Beschriftungen auseinandergezogen, Bild breiter.
# Methods: abb1_lineal.png
# 1. Rotverschiebungen aus den beiden Experimenten und dem eigenen Fit an K4 übernommen.
# 2. Mit dem Modell Planck 2018 in Lichtlaufzeit umgerechnet.
# 3. Bereich, in dem die Hα-Linie ins Spektrum fällt, für z 0,9 bis 1,8 eingetragen.
fig,ax=plt.subplots(figsize=(7.7,3.5)); ax.set(xlim=(-.3,14.3),ylim=(-2.7,3.9)); ax.set_yticks([])
for s in('left','right','top'): ax.spines[s].set_visible(False)
E=Planck18.age(0).value; ax.plot([0,E],[0,0],color=T,lw=2.5,solid_capstyle='butt',zorder=2)
ax.fill_between([lb(.9),lb(1.8)],-.3,.3,color=B,alpha=.25,lw=0,zorder=1); ax.fill_between([lb(3),lb(6)],-.3,.3,color=O,alpha=.3,lw=0,zorder=1)
def mk(x,txt,y,c,m='o',ha='center',dx=0,ms=7): ax.plot([x,x],[0,y],color=c,lw=.9,zorder=1); ax.plot(x,0,m,color=c,ms=ms,mec='white',zorder=3); ax.text(x+dx,y+.12,txt,ha=ha,va='bottom',color=c)
mk(0,'heute',.6,T,ha='left',dx=-.15); mk(4.57,'Sonne und Erde\nentstehen',.6,T); mk(E,'Urknall',.6,T,ha='right',dx=.35)
mk(lb(1.27),'mittlere Galaxie\nim ersten Feld',.6,B,ha='right',dx=.75); mk(lb(1.7322),'Quasar K4',2.75,B,'*',ms=14); mk(lb(3.64),'verdächtige Häufung\nim zweiten Feld',1.6,O,'D')
ax.text((lb(.9)+lb(1.8))/2-.2,-.5,'Hier kann Euclid die rote\nWasserstofflinie sehen',ha='center',va='top',color=B); ax.text(12.2,-.5,'„sehr ferne“ Galaxien\ndes zweiten Experiments',ha='center',va='top',color=O)
ax.set_xlabel('So lange war das Licht unterwegs (Milliarden Jahre)'); ax.set_xticks(range(0,15,2))
fig.savefig('abb/abb1_lineal.png'); check_figure(fig,'abb/abb1_lineal.png',final_width_in=6.5,min_pt=8,pictures=False); plt.close(fig)
# Shows: abb2_feld.png: zwei Histogramme, links Zahl nach Helligkeit, rechts Anteil nach Rotverschiebung, je für auch im sichtbaren Licht und nur im Infrarot gefundene Quellen; Median der Rotverschiebung 1,27 gegen 1,66.
# Changed: abb2_feld.png: Achsentext gekürzt.
# Methods: abb2_feld.png
# 1. Quellen des ersten Experiments mit dessen Qualitätsschnitt, Sterne nach Katalog entfernt.
# 2. Getrennt danach, ob der Katalog einen Sterntest im sichtbaren Licht enthält.
# 3. Links Zahl je halbe Größenklasse, rechts Anteil je Gruppe in Schritten von 0,2.
fig,(a,b)=plt.subplots(1,2,figsize=(6.4,3),layout='constrained'); v,n=d['feld_vis'],d['feld_nir']; m=np.arange(16,28.01,.5); z=np.arange(0,6.01,.2)
for q,c,l,ls in((v,B,'auch im sichtbaren Licht','-'),(n,O,'nur im Infrarot','--')):
    a.stairs(np.array(q[0])/1000,m,color=c,lw=2,ls=ls,label=l); a.stairs(np.array(q[0])/1000,m,color=c,alpha=.12,fill=True); y=np.array(q[1])/sum(q[1])*100; b.stairs(y,z,color=c,lw=2,ls=ls); b.stairs(y,z,color=c,alpha=.12,fill=True)
a.set(xlabel='Größenklasse (rechts: schwächer)',ylabel='Quellen (Tausend)',xlim=(16,28),ylim=(0,14)); b.set(xlabel='Rotverschiebung z',ylabel='Anteil der Gruppe (%)',xlim=(0,6),ylim=(0,15))
b.text(1.75,11.2,'Median 1,27',color=B); b.text(2.3,9.6,'Median 1,66',color=O); a.legend(loc='upper left'); panel_letter(a,'a'); panel_letter(b,'b')
fig.savefig('abb/abb2_feld.png'); check_figure(fig,'abb/abb2_feld.png',final_width_in=6.5,min_pt=8,pictures=False); plt.close(fig)
k=dict(np.load(C+'k4.npz')); f=json.load(open(C+'k4fit.json')); t=Table.read(glob.glob('eingaben/Experiment-5.5/data/*_105.xml')[0]); mk1=np.asarray(t['MASK']).astype(int)
k1=dict(w=np.asarray(t['WAVELENGTH'],float),s=np.asarray(t['SIGNAL'],float),g=(mk1%2==0)&(mk1<64))
# Shows: abb3_quasar.png: zwei Spektren, Helligkeit gegen Wellenlänge; oben K4 mit Hβ und Hα am erwarteten Ort, unten K1, wo die im Katalog behauptete Linie fehlt.
# Changed: abb3_quasar.png: Beschriftung von Hβ verschoben.
# Methods: abb3_quasar.png
# 1. Euclid-Spektren aus dem Archiv, vom Archiv als schlecht markierte Bildpunkte weggelassen.
# 2. Oben Hα (Lorentz-Profil) und Hβ (Gauß-Profil) getrennt angepasst.
# 3. Unten gestrichelt die Linie, wie sie nach dem Linienfluss im Katalog aussehen müsste.
fig,(a,b)=plt.subplots(2,1,figsize=(6.4,4.5),layout='constrained',sharex=True)
for ax,q in((a,k),(b,k1)): y=np.where(q['g'],q['s'],np.nan)*10; ax.plot(q['w']/1e4,y,color=G,lw=1,drawstyle='steps-mid')
L=f['lor']; x=np.linspace(17485,18385,400); a.plot(x/1e4,10*f['sc']*(L[3]+L[4]*(x-L[1])/1000+L[0]/(1+((x-L[1])/L[2])**2)),color=B,lw=2)
H=f['hb']; x=np.linspace(13053,13513,300); a.plot(x/1e4,10*f['sc']*(H[3]+H[4]*(x-H[1])/1000+H[0]*np.exp(-.5*((x-H[1])/H[2])**2)),color=B,lw=2)
a.set_ylim(0,4.8); a.text(1.781,3.6,'Hα',color=B,ha='right'); a.text(1.328,2.55,'Hβ',color=B,ha='center'); a.set_title('K4: zwei Wasserstofflinien, beide am erwarteten Platz')
lam=6564.6*2.3484377861; sg=lam/380/2.355; x=np.linspace(lam-300,lam+300,400); base=np.nanmedian(k1['s'][k1['g']])*10; pk=78.84/(sg*np.sqrt(2*np.pi))
b.plot(x/1e4,base+10*pk*np.exp(-.5*((x-lam)/sg)**2),color=O,lw=1.8,ls='--'); b.text(lam/1e4+.01,base+7*pk,'So müsste die Linie\nlaut Katalog aussehen',color=O,va='center'); b.set_title('K1: Die Linie aus dem Katalog fehlt'); b.set_xlabel('Wellenlänge (µm)'); b.set_xlim(1.19,1.905); b.set_ylim(0,22)
fig.supylabel('Helligkeit (10$^{-17}$ erg s$^{-1}$ cm$^{-2}$ Å$^{-1}$)',fontsize=10)
fig.savefig('abb/abb3_quasar.png'); check_figure(fig,'abb/abb3_quasar.png',final_width_in=6.5,min_pt=8,pictures=False); plt.close(fig)
# Shows: abb4_halo.png: links Dichte angeblich ferner Quellen gegen Abstand, um Sterne mit und ohne Warnfilter und um Galaxien; rechts Histogramm der Rotverschiebungen; um Sterne bis 26-fach, mit Filter bis 20-fach.
# Changed: abb4_halo.png: Legenden gekürzt.
# Methods: abb4_halo.png
# 1. Quellen des zweiten Experiments mit z über 3 und heller als Größenklasse 24.
# 2. Links Zahl in Ringen um DESI-Sterne und DESI-Galaxien, geteilt durch die Zahl um verschobene Zufallsorte.
# 3. Gefiltert heißt: nur Quellen mit spurious_flag gleich 0.
# 4. Rechts Zahl je Schritt von 0,05 in der Rotverschiebung.
R=np.array(d['R']); mid=(R[1:]+R[:-1])/2
fig,(a,b)=plt.subplots(1,2,figsize=(6.4,3.1),layout='constrained')
for key,c,mm,l,ls in(('alle_STAR',O,'o','um Sterne, alle','-'),('flag0_STAR',O,'s','um Sterne, gefiltert','--'),('alle_GALAXY',B,'^','um Galaxien, alle','-')): a.plot(mid,d[key][2],color=c,marker=mm,ls=ls,ms=5,lw=1.6,mfc='white' if ls=='--' else c,label=l)
a.axhline(1,color=G,lw=.8,ls=':'); a.set(xscale='log',xlabel='Abstand (Bogensekunden)',ylabel='Vielfaches des Zufälligen',ylim=(-.8,39),xlim=(.65,30)); a.set_xticks([1,2,5,10,20],['1','2','5','10','20']); a.minorticks_off(); a.legend(loc='upper left')
e=np.array(d['hz'][0]); b.stairs(d['hz'][1],e,color=O,lw=1.8,label='alle'); b.stairs(d['hz'][2],e,color=O,lw=1.4,ls='--',label='gefiltert'); b.stairs(d['hz'][2],e,color=O,alpha=.15,fill=True)
b.set(xlabel='angebliche Rotverschiebung z',ylabel='Quellen je Schritt von 0,05',xlim=(3,6),ylim=(0,3500)); b.text(3.76,2450,'Spitze bei z ≈ 3,64',color=T); b.legend(loc='upper right'); panel_letter(a,'a'); panel_letter(b,'b')
fig.savefig('abb/abb4_halo.png'); check_figure(fig,'abb/abb4_halo.png',final_width_in=6.5,min_pt=8,pictures=False); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B D E G O T a apply_figure_style ax c check_figure fig goodness_arrow k lb m mk o panel_crops panel_letter render_check s set_frame x y z", back=0)

# ── cell 24 · succeeded ────────────────────────────────────────────

import os, matplotlib.pyplot as plt; from astropy.cosmology import Planck18
try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
apply_figure_style(sizes=(10,9,8.5)); B,O,G,T='#1F5FA8','#C8590A','#6B6B6B','#222222'; lb=lambda z: float(Planck18.lookback_time(z).value)
# Shows: abb1_lineal.png: Zeitstrahl der Lichtlaufzeit in Milliarden Jahren mit beiden Euclid-Experimenten, Quasar K4 und Vergleichsmarken; das Licht von K4 war 10,0 Milliarden Jahre unterwegs.
# Changed: abb1_lineal.png: untere Beschriftungen versetzt.
# Methods: abb1_lineal.png
# 1. Rotverschiebungen aus den beiden Experimenten und dem eigenen Fit an K4 übernommen.
# 2. Mit dem Modell Planck 2018 in Lichtlaufzeit umgerechnet.
# 3. Bereich, in dem die Hα-Linie ins Spektrum fällt, für z 0,9 bis 1,8 eingetragen.
fig,ax=plt.subplots(figsize=(8,3.7)); ax.set(xlim=(-.3,14.3),ylim=(-3.3,3.7)); ax.set_yticks([])
for s in('left','right','top'): ax.spines[s].set_visible(False)
E=Planck18.age(0).value; ax.plot([0,E],[0,0],color=T,lw=2.5,solid_capstyle='butt',zorder=2)
ax.fill_between([lb(.9),lb(1.8)],-.3,.3,color=B,alpha=.25,lw=0,zorder=1); ax.fill_between([lb(3),lb(6)],-.3,.3,color=O,alpha=.3,lw=0,zorder=1)
def mk(x,txt,y,c,m='o',ha='center',dx=0,ms=7): ax.plot([x,x],[0,y],color=c,lw=.9,zorder=1); ax.plot(x,0,m,color=c,ms=ms,mec='white',zorder=3); ax.text(x+dx,y+.12,txt,ha=ha,va='bottom',color=c)
mk(0,'heute',.6,T,ha='left',dx=-.15); mk(4.57,'Sonne und Erde\nentstehen',.6,T); mk(E,'Urknall',.6,T,ha='right',dx=.35)
mk(lb(1.27),'mittlere Galaxie\nim ersten Feld',.6,B,ha='right',dx=.75); mk(lb(1.7322),'Quasar K4',2.75,B,'*',ms=14); mk(lb(3.64),'verdächtige Häufung\nim zweiten Feld',1.6,O,'D')
ax.text((lb(.9)+lb(1.8))/2,-.5,'Hier kann Euclid die rote\nWasserstofflinie sehen',ha='center',va='top',color=B)
ax.plot([12.4,12.4],[-.3,-1.75],color=O,lw=.9); ax.text(12.4,-1.85,'„sehr ferne“ Galaxien\ndes zweiten Experiments',ha='center',va='top',color=O)
ax.set_xlabel('So lange war das Licht unterwegs (Milliarden Jahre)'); ax.set_xticks(range(0,15,2))
fig.savefig('abb/abb1_lineal.png'); check_figure(fig,'abb/abb1_lineal.png',final_width_in=6.5,min_pt=8,pictures=False); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C I R W f x", back=0)

# ── cell 25 · succeeded ────────────────────────────────────────────

import os,pickle,pandas as pd
C=os.environ['CS_WORKDIR']+'/.cache/'
for f in('R','I','W'):
    x=pickle.load(open(C+f+'.pkl','rb')); print(f,type(x),getattr(x,'shape',None)); print(x.dtypes if hasattr(x,'dtypes') else str(x)[:500]); print(x.head(3).to_string() if hasattr(x,'head') else '')
print(os.listdir(C))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C c ci dec f hi k lo n ra", back=0)

# ── cell 26 · succeeded ────────────────────────────────────────────

import os,pickle,numpy as np,pandas as pd; from scipy.stats import beta
C=os.environ['CS_WORKDIR']+'/.cache/'; R2=pickle.load(open(C+'R2.pkl','rb')); W2=pickle.load(open(C+'W2.pkl','rb')); print(R2.dtypes.to_string()); print(R2.head(3).to_string()); print([c for c in W2.columns if c not in('ra','dec')][:60],len(W2))
def ci(k,n): 
    if n==0: return '0/0'
    lo=beta.ppf(.025,k,n-k+1) if k else 0; hi=beta.ppf(.975,k+1,n-k) if k<n else 1; return f'{k}/{n} = {100*k/n:.1f} % [{100*lo:.1f}; {100*hi:.1f}]'

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C L P R R2 S a b c ci d f g hi i k key lam lo n nm p q r rest s t v x z", back=0)

# ── cell 27 · succeeded ────────────────────────────────────────────

import os,pickle,numpy as np,pandas as pd; from scipy.stats import beta
C=os.environ['CS_WORKDIR']+'/.cache/'; R=pickle.load(open(C+'R2.pkl','rb'))
def ci(k,n): 
    k,n=int(k),int(n)
    if n==0: return '0/0'
    lo=beta.ppf(.025,k,n-k+1) if k else 0; hi=beta.ppf(.975,k+1,n-k) if k<n else 1; return f'{k}/{n} = {100*k/n:.1f} % [{100*lo:.1f}; {100*hi:.1f}]'
R=R[(R.ng>=300)&np.isfinite(R.s)]; R['p']=R.s>=5; f,r=R[R.falsch],R[R.richtig]; print(len(R),len(f),len(r)); print('falsch',ci(f.p.sum(),len(f)),'richtig',ci(r.p.sum(),len(r)))
b=pd.concat([f,r]); print('P(richtig|bestanden)',ci((b.p&b.richtig).sum(),b.p.sum()),'P(falsch|durchgefallen)',ci((~b.p&b.falsch).sum(),(~b.p).sum()), 'vorher richtig',ci(b.richtig.sum(),len(b)))
for t in('GALAXY','QSO','STAR'):
    print(t,'falsch',ci(f[f.typ==t].p.sum(),(f.typ==t).sum()),'richtig',ci(r[r.typ==t].p.sum(),(r.typ==t).sum()))
for a,c in((10,15),(15,20),(20,30),(30,50),(50,1e9)):
    q=b[(b.sncat>=a)&(b.sncat<c)]; print(a,c,'Katalog richtig',ci(q.richtig.sum(),len(q)),'falsch&best',ci((q.falsch&q.p).sum(),q.falsch.sum()),'typ falsch',q[q.falsch].typ.value_counts().to_dict(),'richtig',q[q.richtig].typ.value_counts().to_dict())
b['erw']=b.F/(b.e*13.4); b['pzok']=abs(b.phz-b.zs)<=.15*(1+b.zs)
for nm,q in(('falsch',b[b.falsch]),('richtig',b[b.richtig])): print(nm,'erw S/N Median',q.erw.median(), 'Photo-z passt',ci(q.pzok.sum(),len(q)),'Test+Photo-z',ci((q.p&q.pzok).sum(),len(q)))
g=b[b.p&b.pzok]; print('P(richtig | Test und Photo-z)',ci(g.richtig.sum(),len(g)))
x=b[b.falsch&b.p&(b.typ!='STAR')].copy(); lam=6564.6*(1+x.zs); x['rest']=lam/(1+x.z)
L=dict(OII=3728.5,Hb=4862.7,OIII5=5008.2,OIII4=4960.3,Ha=6564.6,SII=6725,SIII9=9533,SIII90=9071,HeI=10833,PaG=10941,PaB=12822,PaD=10052,MgII=2799,CIII=1909,Lya=1216,CIV=1549)
x['li']=[min(L,key=lambda k:abs(L[k]/v-1)) for v in x.rest]; x['d']=[min(abs(L[k]/v-1) for k in L) for v in x.rest]; print('bestandene falsche ohne Sterne',len(x),'an bekannter Linie (<0,5 %)',(x.d<.005).sum()); print(x[x.d<.005].li.value_counts().to_dict()); print(x.sort_values('sncat',ascending=False)[['typ','z','zs','sncat','s','erw','rest','li','d']].head(12).round(3).to_string())
print('Zufallserwartung Linientreffer', np.mean([np.mean([min(abs(L[k]/v-1) for k in L)<.005 for v in 6564.6*(1+x.zs.sample(frac=1,random_state=i).values)/(1+x.z.values)]) for i in range(200)]))

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C G I O R R2 S T _ a apply_figure_style ax b c check_figure de e f fig goodness_arrow hi i k l lo m n o p panel_crops panel_letter pz q r render_check rows s set_frame v w x y", back=0)

# ── cell 28 · succeeded ────────────────────────────────────────────

import os,pickle,numpy as np,pandas as pd,matplotlib.pyplot as plt; from scipy.stats import beta
C=os.environ['CS_WORKDIR']+'/.cache/'; R=pickle.load(open(C+'R2.pkl','rb')); R1=pickle.load(open(C+'R.pkl','rb')); I=pickle.load(open(C+'I.pkl','rb'))
try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
apply_figure_style(sizes=(10,9,8.5)); B,O,G,T='#1F5FA8','#C8590A','#6B6B6B','#222222'
def pc(k,n): return 100*k/n,100*(beta.ppf(.025,k,n-k+1) if k else 0),100*(beta.ppf(.975,k+1,n-k) if k<n else 1)
de=lambda x:f'{x:.1f}'.replace('.',',')
R=R[(R.ng>=300)&np.isfinite(R.s)]; R['p']=R.s>=5; R['pz']=abs(R.phz-R.zs)<=.15*(1+R.zs); f,r=R[R.falsch],R[R.richtig]; b=pd.concat([f,r])
for n,q in(('falsch',f),('richtig',r)): e=q.F/q.e; print(n,'erwartetes S/N (Fluss/Fehler) Median',round(e.median(),2),'Anteil >=7',round((e>=7).mean(),3),'Test bei erw>=7',int(q.p[e>=7].sum()),(e>=7).sum())
s=R1.sB.dropna(); c=R1.sC.dropna(); rows=[('gewürfelt',(s>=5).sum(),len(s),O),('aus dem Katalog',(c>=5).sum(),len(c),O),('aus dem Katalog,\nstärkste Linien',f.p.sum(),len(f),O),('richtige Werte,\nstärkste Linien',r.p.sum(),len(r),B)]
print([(a[0],a[1],a[2],pc(int(a[1]),a[2])) for a in rows])
# Shows: abb5_linientest.png: links Punkte mit 95-%-Bereich, Anteil bestandener Tests für falsche und richtige Rotverschiebungen, 0,4 bis 39,1 % gegen 97,5 %; rechts Linie, Anteil gefundener eingesetzter Linien gegen ihre Stärke.
# Methods: abb5_linientest.png
# 1. Linientest von Experiment 5.5 unverändert auf Euclid-Spektren mit bekannter Entfernung aus DESI angewandt.
# 2. Links falsche Werte: zufällig vertauscht, aus dem Katalog, und aus dem Katalog mit Linienstärke ab 10 (neue Stichprobe).
# 3. Balken links sind 95-%-Bereiche nach Clopper und Pearson.
# 4. Rechts künstliche Linien bekannter Stärke in echte Spektren eingesetzt und gezählt, wie oft der Test sie findet.
fig,(a,bx)=plt.subplots(1,2,figsize=(6.4,3.1),layout='constrained',gridspec_kw=dict(width_ratios=[1.15,1]))
for i,(l,k,n,co) in enumerate(rows):
    m,lo,hi=pc(int(k),n); y=3-i; a.plot([lo,hi],[y,y],color=co,lw=2); a.plot(m,y,'o' if co==O else 's',color=co,ms=7); a.text(m if m<90 else 97,y+.2,de(m)+' %',ha='center' if m>8 and m<90 else ('right' if m>90 else 'left'),va='bottom',color=co)
a.set_yticks([3,2,1,0],['falsch, gewürfelt','falsch, aus dem\nKatalog','falsch, Katalog,\nstärkste Linien','richtig, Katalog,\nstärkste Linien']); a.set(xlim=(-3,103),ylim=(-.5,3.7),xlabel='bestehen den Test (%)'); a.set_xticks([0,25,50,75,100])
ws=sorted(I.w.unique()); q=[pc(int((I.s1[I.w==w]>=5).sum()),int((I.w==w).sum())) for w in ws]; print(list(zip(ws,q)))
bx.plot(ws,[v[0] for v in q],'o-',color=B,lw=1.8,ms=5); bx.fill_between(ws,[v[1] for v in q],[v[2] for v in q],color=B,alpha=.2,lw=0); bx.set(xlabel='Stärke der eingesetzten Linie\n(Vielfaches des Rauschens)',ylabel='vom Test gefunden (%)',xlim=(0,31),ylim=(0,104)); bx.text(9.5,70,'Unter etwa 7 übersieht\nder Test viele\nechte Linien',va='top',color=T)
panel_letter(a,'a',dx=-.5); panel_letter(bx,'b'); fig.savefig('abb/abb5_linientest.png'); check_figure(fig,'abb/abb5_linientest.png',final_width_in=6.5,min_pt=8,pictures=False); plt.close(fig)
S=[('vor dem Test',b),('Test bestanden',b[b.p]),('Test bestanden und\nFarbe passt dazu',b[b.p&b.pz]),('Test nicht bestanden',b[~b.p])]
print([(l,int(q.richtig.sum()),len(q)) for l,q in S])
# Shows: abb6_wert.png: gestapelte Balken, Anteil richtiger und falscher Katalogwerte je Prüfergebnis; richtig sind 53 % vor dem Test, 74 % nach bestandenem Test, 91 % mit passender Farbe, 5 % nach nicht bestandenem Test.
# Methods: abb6_wert.png
# 1. Neue Stichprobe: Euclid-Quellen mit bekannter Entfernung aus DESI und Linienstärke ab 10 im Katalog.
# 2. Nach dem Ergebnis des Linientests aufgeteilt und gezählt, wie viele Katalogwerte stimmen.
# 3. Farbe passt heißt: Entfernung aus der Farbe weicht höchstens um 0,15·(1+z) ab; diese Zusatzregel entstand nach Sicht der Daten.
fig,ax=plt.subplots(figsize=(6.4,2.6),layout='constrained')
for i,(l,q) in enumerate(S):
    w=100*q.richtig.mean(); ax.barh(3-i,w,color=B,height=.62,label='Entfernung richtig' if i==0 else None); ax.barh(3-i,100-w,left=w,color='#E9B48F',hatch='///',edgecolor='white',lw=0,height=.62,label='Entfernung falsch' if i==0 else None)
    ax.text(w-1.5 if w>15 else w+2,3-i,f'{w:.0f} %',ha='right' if w>15 else 'left',va='center',color='white' if w>15 else T,bbox=None if w>15 else dict(fc='#F6E1D3',ec='none',pad=1.5)); ax.text(101,3-i,f'n = {len(q)}',va='center',color=G)
ax.set_yticks([3,2,1,0],[l for l,_ in S]); ax.set(xlim=(0,100),xlabel='Anteil der Katalogeinträge (%)'); fig.legend(loc='outside upper right',ncols=2)
fig.savefig('abb/abb6_wert.png'); check_figure(fig,'abb/abb6_wert.png',final_width_in=6.5,min_pt=8,pictures=False); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C P R R2 W W2 ci f hi k lo m n p q z", back=0)

# ── cell 29 · succeeded ────────────────────────────────────────────

import os,pickle,numpy as np,pandas as pd; from scipy.stats import beta
C=os.environ['CS_WORKDIR']+'/.cache/'; R=pickle.load(open(C+'R2.pkl','rb')); W=pickle.load(open(C+'W2.pkl','rb')).drop_duplicates('object_id').set_index('object_id')
def ci(k,n): 
    k,n=int(k),int(n); lo=beta.ppf(.025,k,n-k+1) if k else 0; hi=beta.ppf(.975,k+1,n-k) if k<n else 1; return f'{k}/{n} = {100*k/max(n,1):.1f} % [{100*lo:.1f}; {100*hi:.1f}]'
R=R[(R.ng>=300)&np.isfinite(R.s)&(R.falsch|R.richtig)].copy(); R['p']=R.s>=5
f=W.mer_flux_detection_total.reindex(R.id).values; R['vis']=23.9-2.5*np.log10(f); R['vd']=W.mer_vis_det.reindex(R.id).values
col=abs(R.zs-R.phz)<.3; pt=R.ps>.9; mag=(R.vis>20)&(R.vis<24); regel=(col&mag&(R.P>.99))|pt; print('fehlende ps',R.ps.isna().sum(),'phz',R.phz.isna().sum())
for n,m in(('nur Farbe <0,3',col),('Farbe<0,3 oder punktförmig',col|pt),('volle Vorauswahl 5.5 (P>0,99)',regel),('volle Vorauswahl ohne P',(col&mag)|pt),('punktförmig',pt),('0,15(1+z)',abs(R.zs-R.phz)<=.15*(1+R.zs)),('Farbe<0,3 und 20<VIS<24',col&mag)):
    q=R[m]; print(n,'| ohne Test richtig',ci(q.richtig.sum(),len(q)),'| mit Test',ci((q.richtig&q.p).sum(),q.p.sum()),'| behält Richtige',ci((R.richtig&m&R.p).sum(),R.richtig.sum()))
q=R[pt]; print(q.groupby(['typ','richtig','p']).size())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C G O R R2 S T _ a apply_figure_style ax b c check_figure f fig goodness_arrow i k l n p panel_crops panel_letter q render_check set_frame w", back=0)

# ── cell 30 · succeeded ────────────────────────────────────────────

import os,pickle,shutil,numpy as np,pandas as pd,matplotlib.pyplot as plt
C=os.environ['CS_WORKDIR']+'/.cache/'; R=pickle.load(open(C+'R2.pkl','rb'))
try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
apply_figure_style(sizes=(10,9,8.5)); B,O,G,T='#1F5FA8','#C8590A','#6B6B6B','#222222'
b=R[(R.ng>=300)&np.isfinite(R.s)&(R.falsch|R.richtig)].copy(); b['p']=b.s>=5; b['c']=abs(b.zs-b.phz)<.3
S=[('vor dem Test',b),('Test bestanden',b[b.p]),('Test bestanden und\nFarbe passt dazu',b[b.p&b.c]),('Test nicht bestanden',b[~b.p])]
print([(l,int(q.richtig.sum()),len(q)) for l,q in S])
# Shows: abb6_wert.png: gestapelte Balken, Anteil richtiger und falscher Katalogwerte je Prüfergebnis; richtig sind 53 % vor dem Test, 74 % nach bestandenem Test, 93 % mit passender Farbe, 5 % nach nicht bestandenem Test.
# Changed: abb6_wert.png: Farbregel jetzt genau wie in Experiment 5.5 vorgeschlagen.
# Methods: abb6_wert.png
# 1. Neue Stichprobe: Euclid-Quellen mit bekannter Entfernung aus DESI und Linienstärke ab 10 im Katalog.
# 2. Nach dem Ergebnis des Linientests aufgeteilt und gezählt, wie viele Katalogwerte stimmen.
# 3. Farbe passt heißt: Rotverschiebung aus der Farbe weicht um weniger als 0,3 ab, wie in Experiment 5.5 vorgeschlagen.
fig,ax=plt.subplots(figsize=(6.4,2.6),layout='constrained')
for i,(l,q) in enumerate(S):
    w=100*q.richtig.mean(); ax.barh(3-i,w,color=B,height=.62,label='Entfernung richtig' if i==0 else None); ax.barh(3-i,100-w,left=w,color='#E9B48F',hatch='///',edgecolor='white',lw=0,height=.62,label='Entfernung falsch' if i==0 else None)
    ax.text(w-1.5 if w>15 else w+2,3-i,f'{w:.0f} %',ha='right' if w>15 else 'left',va='center',color='white' if w>15 else T,bbox=None if w>15 else dict(fc='#F6E1D3',ec='none',pad=1.5)); ax.text(101,3-i,f'n = {len(q)}',va='center',color=G)
ax.set_yticks([3,2,1,0],[l for l,_ in S]); ax.set(xlim=(0,100),xlabel='Anteil der Katalogeinträge (%)'); fig.legend(loc='outside upper right',ncols=2)
fig.savefig('abb/abb6_wert.png'); check_figure(fig,'abb/abb6_wert.png',final_width_in=6.5,min_pt=8,pictures=False); plt.close(fig)
shutil.copy('abb/abb6_wert.png','ergebnisse/abbildungen/abb6_wert.png')

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B _ a b d f k ls n p q t x", back=0)

# ── cell 31 · succeeded ────────────────────────────────────────────

import urllib.request,re
B='https://nasa-irsa-euclid-dr1.s3.amazonaws.com/'
def ls(p,d='/',n=1000):
    u=f'{B}?list-type=2&prefix={p}&max-keys={n}'+(f'&delimiter={d}' if d else ''); x=urllib.request.urlopen(u,timeout=30).read().decode()
    return re.findall('<Prefix>([^<]+)</Prefix>',x)[1 if p else 0:],list(zip(re.findall('<Key>([^<]+)</Key>',x),re.findall('<Size>([^<]+)</Size>',x)))
def walk(p,t=0):
    a,b=ls(p); print('  '*t,p,len(a),len(b),[k for k,_ in b[:3]])
    if t<3:
        for q in a[:14]: walk(q,t+1)
walk('')

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B a a2 b c d f k ls n p q r s x", back=0)

# ── cell 32 · succeeded ────────────────────────────────────────────

import urllib.request,re
B='https://nasa-irsa-euclid-dr1.s3.amazonaws.com/'
def ls(p,d='/',n=1000):
    x=urllib.request.urlopen(f'{B}?list-type=2&prefix={p}&max-keys={n}'+(f'&delimiter={d}' if d else ''),timeout=30).read().decode()
    return [q for q in re.findall('<Prefix>([^<]+)</Prefix>',x) if q!=p],list(zip(re.findall('<Key>([^<]+)</Key>',x),re.findall('<Size>([^<]+)</Size>',x)))
print(ls('')[0]); top=ls('dr1/')[0]; print(top)
for p in top:
    for c in ('102024535','102024534'):
        for q in (f'{p}{c}/',):
            a,b=ls(q)
            if a or b:
                print(q,a,len(b)); [print('   ',k,round(int(s)/1e6,1),'MB') for k,s in b[:12]]
                for r in a: 
                    a2,b2=ls(r); print('   ',r,a2,[(k.split('/')[-1],round(int(s)/1e6,1)) for k,s in b2[:8]])

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B D H M R _ a b bp c d ex f h i k n o p q r rng s t x x0 y", back=0)

# ── cell 33 · succeeded ────────────────────────────────────────────

import urllib.request,re,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
B='https://nasa-irsa-euclid-dr1.s3.amazonaws.com/'
os.makedirs(os.environ['CS_WORKDIR']+'/.cache',exist_ok=True)
RA,DE=90.91170419,-45.24553974
def keys(p):
    x=urllib.request.urlopen(f'{B}?list-type=2&prefix={p}',timeout=30).read().decode()
    return re.findall('<Key>([^<]+)</Key>',x)
def rng(k,a,b):
    r=urllib.request.Request(B+k,headers={'Range':f'bytes={a}-{b}'})
    r=urllib.request.urlopen(r,timeout=80); assert r.status==206; return r.read()
ks=keys('dr1/MER/102024535/')
def pick(s): return [k for k in ks if 'BGSUB-MOSAIC-'+s+'_' in k and k.endswith('.fits')][0]
H={}
def cut(n,s,half=600):
    k=pick(s); raw=rng(k,0,2880*12-1); h={}; i=0
    while True:
        c=raw[i:i+80].decode('ascii'); i+=80
        if c.startswith('END'): break
        if c[8:10]=='= ': h[c[:8].strip()]=c[10:].split('/')[0].strip().strip("'").strip()
    off=-(-i//2880)*2880
    f=lambda q:float(h[q])
    nx,ny=int(h['NAXIS1']),int(h['NAXIS2'])
    a0,d0=np.radians([f('CRVAL1'),f('CRVAL2')]); a,d=np.radians([RA,DE])
    D=np.sin(d)*np.sin(d0)+np.cos(d)*np.cos(d0)*np.cos(a-a0)
    xi=np.degrees(np.cos(d)*np.sin(a-a0)/D); et=np.degrees((np.sin(d)*np.cos(d0)-np.cos(d)*np.sin(d0)*np.cos(a-a0))/D)
    if 'CD1_1' in h: M=np.array([[f('CD1_1'),float(h.get('CD1_2',0))],[float(h.get('CD2_1',0)),f('CD2_2')]])
    else: M=np.array([[f('CDELT1')*float(h.get('PC1_1',1)),0],[0,f('CDELT2')*float(h.get('PC2_2',1))]])
    x,y=np.linalg.solve(M,[xi,et])+[f('CRPIX1')-1,f('CRPIX2')-1]
    ix,iy=int(round(x)),int(round(y)); bp=abs(int(h['BITPIX']))//8
    y0=max(0,iy-half);y1=min(ny,iy+half+1);x0=max(0,ix-half);x1=min(nx,ix+half+1)
    parts=np.array_split(np.arange(y0,y1),4)
    im=np.vstack([np.frombuffer(rng(k,off+int(p[0])*nx*bp,off+(int(p[-1])+1)*nx*bp-1),dtype='>f%d'%bp).reshape(len(p),nx)[:,x0:x1].astype('f4') for p in parts])
    return n,im,(x-x0,y-y0),M,{q:h.get(q) for q in('CTYPE1','NAXIS1','NAXIS2','BITPIX','FILTER','MAGZERO','ZP_STACK','EXTNAME','XTENSION','DATE-OBS')},k.split('/')[-1]
with ThreadPoolExecutor(4) as ex: R=list(ex.map(lambda t:cut(*t),[('VIS','VIS'),('Y','NIR-Y'),('J','NIR-J'),('H','NIR-H')]))
o={}
for n,im,p,M,h,k in R:
    cy,cx=int(round(p[1])),int(round(p[0])); s=im[cy-10:cy+11,cx-10:cx+11]; j=np.unravel_index(np.nanargmax(s),s.shape)
    print(n,im.shape,'Position',np.round(p,2),'Pixel"',round(abs(M[1,1])*3600,4),'M',M.tolist(),h,k); print('   Rausch',np.nanpercentile(im,[1,16,50,84,99.9]),'Max nahe K4',s[j],'Versatz px',(j[1]-10,j[0]-10))
    o[n]=im; o[n+'_p']=np.array(p)
np.savez_compressed(os.environ['CS_WORKDIR']+'/.cache/k4bild.npz',**o)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C F H T a apply_figure_style ax b c cx cy d f fig h i im k mag n o pk q r s t v w x y", back=0)

# ── cell 34 · succeeded ────────────────────────────────────────────

import os, numpy as np
from scipy import ndimage as nd
try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError): print("figure helpers not loaded"); apply_figure_style=lambda **k:None
import matplotlib.pyplot as plt
C=os.environ['CS_WORKDIR']+'/.cache/'; d=np.load(C+'k4bild.npz'); v=d['VIS']
s=nd.gaussian_filter(v,1.0); lab,n=nd.label(s>0.02); idx=np.arange(1,n+1)
pk=nd.maximum_position(s,lab,idx); yy,xx=np.mgrid[:1201,:1201]
def meas(im,y,x):
    b=im[y-45:y+46,x-45:x+46]; yy,xx=np.mgrid[-45:46,-45:46]; r=np.hypot(yy,xx)
    bg=np.median(b[(r>35)]); b=b-bg; w=b*(r<6); cy,cx=(w*yy).sum()/w.sum(),(w*xx).sum()/w.sum()
    r=np.hypot(yy-cy,xx-cx); F=b[r<20].sum(); 
    rs=np.arange(.5,20,.25); cg=np.array([b[r<q].sum() for q in rs])/F
    return F,np.interp(.5,cg,rs)*.1,b[r<2.5].sum()/F,b[(r>5)&(r<15)].sum()/F
T=[]
for i,(y,x) in enumerate(pk):
    if 50<y<1150 and 50<x<1150 and s[y,x]>0.15:
        F,rh,c,h=meas(v,y,x)
        if F>0: T.append((y,x,24.5-2.5*np.log10(F),rh,c,h,v[y-3:y+4,x-3:x+4].max()))
T=np.array(T); T=T[np.argsort(T[:,2])]
print('y x mag halblichtradius" kern halo peak'); print(np.round(T[T[:,2]<22],3))
print('K4 H-Band', np.round(meas(d['H'],600,600),3))
apply_figure_style(); fig,ax=plt.subplots(1,2,figsize=(14,7))
f=lambda im,a,b:np.arcsinh(np.clip(im,0,None)/a)/np.arcsinh(b/a)
ax[0].imshow(np.clip(f(v,.01,3),0,1),origin='lower',cmap='gray'); ax[0].plot(600,600,'o',mfc='none',mec='r',ms=20)
rgb=np.dstack([f(d['H'],2,400),f(d['J'],2,400),f(v,.02,4)]); ax[1].imshow(np.clip(rgb,0,1),origin='lower'); ax[1].plot(600,600,'o',mfc='none',mec='r',ms=20)
for t in T[T[:,2]<21.3]: ax[0].text(t[1],t[0]+15,'%d,%d'%(t[1],t[0]),color='y',fontsize=6)
fig.savefig(C+'blick.png',dpi=110); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C H a apply_figure_style ax b d fig hi im k lo m nm q r x xx y yy", back=0)

# ── cell 35 · succeeded ────────────────────────────────────────────

import os, numpy as np
try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError): print("figure helpers not loaded"); apply_figure_style=lambda **k:None
import matplotlib.pyplot as plt
C=os.environ['CS_WORKDIR']+'/.cache/'; d=np.load(C+'k4bild.npz'); yy,xx=np.mgrid[:1201,:1201]
Z={'VIS':24.5,'Y':29.8,'J':30.1,'H':30.0}
for nm,(y,x) in {'K4':(600,600),'P2':(575,626),'Gal':(590,637),'Stern19.3':(394,399),'Stern19.5':(268,485),'Stern19.98':(419,828),'Stern20.5':(772,738),'Stern20.5b':(554,1005)}.items():
    r=np.hypot(yy-y,xx-x); m={}
    for b in Z:
        im=d[b]; m[b]=Z[b]-2.5*np.log10(im[r<=8].sum())
    print(nm,{k:round(float(q),2) for k,q in m.items()},'VIS-Y',round(float(m['VIS']-m['Y']),2),'Y-H',round(float(m['Y']-m['H']),2),'J-H',round(float(m['J']-m['H']),2))
apply_figure_style(); fig,ax=plt.subplots(1,4,figsize=(20,5.3))
for a,(b,lo,hi) in zip(ax,[('VIS',.008,6),('Y',1,300),('J',1,400),('H',1,400)]):
    a.imshow(np.clip(np.arcsinh(np.clip(d[b][510:691,510:691],0,None)/lo)/np.arcsinh(hi/lo),0,1),origin='lower',cmap='gray',extent=(-9.05,9.05,-9.05,9.05)); a.set_title(b)
fig.savefig(C+'zoom.png',dpi=80); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C G H L R S Z a apply_figure_style ax b c check_figure d fig fl h i im k l rgb s st t top w x y", back=0)

# ── cell 36 · succeeded ────────────────────────────────────────────

import os, numpy as np
from scipy import ndimage as nd
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib.pyplot as plt
C=os.environ['CS_WORKDIR']+'/.cache/'; d=np.load(C+'k4bild.npz')
Z={'VIS':24.5,'Y':29.8,'J':30.1,'H':30.0}
fl={b:d[b]*10**(-0.4*(Z[b]-24.5)) for b in Z}
fl={b:fl[b]-np.median(fl[b]) for b in fl}
V=fl['VIS']; bl=nd.gaussian_filter(V,1.7)
R=np.clip(nd.gaussian_filter(fl['H'],.6),0,None)+.004; G=np.clip(nd.gaussian_filter(fl['Y'],.6),0,None)+.004; Bl=np.clip(bl,0,None)+.004
R=R*.55; G=G*.65
S=np.dstack([R,G,Bl]); S=S/S.max(2,keepdims=True); S=S**.8
L=V*.6+.4*(fl['Y']+fl['H'])/2*.5
def st(im,a=.006,b=2.5): return np.clip(np.arcsinh(np.clip(im,0,None)/a)/np.arcsinh(b/a),0,1)**1.15
rgb=np.clip(S*st(L)[...,None],0,1)
def panel(ax,im,x,y,h,**k):
    ax.imshow(im[y-h:y+h+1,x-h:x+h+1],origin='lower',extent=(-h/10-.05,h/10+.05)*2,interpolation='nearest',**k); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
def bar(ax,h,l,t):
    x=-h/10*.92; y=-h/10*.9; ax.plot([x,x+l],[y,y],color='w',lw=2,solid_capstyle='butt'); ax.text(x,y+h/10*.05,t,color='w',ha='left',va='bottom')
apply_figure_style(sizes=(11,10,9))
fig=plt.figure(figsize=(7.2,6.6)); gs=fig.add_gridspec(2,6,height_ratios=[3.5,2.3],hspace=.13,wspace=.12,left=.01,right=.99,top=.95,bottom=.01)
a=fig.add_subplot(gs[0,:3]); b=fig.add_subplot(gs[0,3:])
panel(a,rgb,600,600,600); a.set_title('Umgebung von K4, zwei Bogenminuten breit'); bar(a,600,20,'20″')
a.add_patch(plt.Rectangle((-9,-9),18,18,fill=False,ec='w',lw=1.2)); a.text(0,10.5,'K4',color='w',ha='center',va='bottom')
panel(b,rgb,600,600,90); b.set_title('Ausschnitt um K4'); bar(b,90,3,'3″')
b.annotate('K4',(-.45,.45),(-3.6,3.6),color='w',ha='center',va='center',arrowprops=dict(arrowstyle='-',color='w',lw=1.2))
b.annotate('Stern',(2.35,-3.0),(-.2,-5.6),color='w',ha='center',va='center',arrowprops=dict(arrowstyle='-',color='w',lw=1.2))
b.text(5.4,1.5,'Galaxie',color='w',ha='center',va='bottom')
for i,(t,x,y) in enumerate([('K4, der Quasar',600,600),('Ein Stern',828,419),('Eine Galaxie',563,477)]):
    c=fig.add_subplot(gs[1,2*i:2*i+2]); panel(c,st(V),x,y,20,cmap='gray',vmin=0,vmax=1); c.set_title(t); bar(c,20,1,'1″')
# Shows: abb4_k4bild.png: Euclid-Aufnahmen von K4: Umgebung, Ausschnitt, darunter K4, ein Stern und eine Galaxie im sichtbaren Licht. Halblichtradius 0,133 Bogensekunden bei K4, 0,124 beim Stern, 0,340 bei der Galaxie.
# Methods:
# 1. Ausschnitte aus den hintergrundbereinigten Euclid-DR1-Mosaiken der Kachel 102024535 (VIS, Y, H), mittig auf die Katalogposition von K4.
# 2. Obere Reihe in Falschfarben: Blau steht für sichtbares Licht, Grün für Y, Rot für H; Farbe aus geglätteten Bildern, Schärfe überwiegend aus VIS.
# 3. Untere Reihe nur VIS, alle drei Kacheln gleich groß und mit derselben Helligkeitsskala.
# 4. Helligkeit durchgehend gestaucht (arcsinh), damit schwache und helle Stellen zugleich sichtbar sind. Norden oben, Osten links.
os.makedirs('abb',exist_ok=True); fig.savefig('abb/abb4_k4bild.png'); check_figure(fig,'abb/abb4_k4bild.png',final_width_in=7.2,min_pt=8); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C D E F G H I L O P R S U X _ a apply_figure_style ax b c cx cy d f fig l m n op q r s st t v w x xx y yy", back=0)

# ── cell 37 · succeeded ────────────────────────────────────────────

import os, numpy as np
from scipy import ndimage as nd, optimize as op
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib.pyplot as plt
C=os.environ['CS_WORKDIR']+'/.cache/'; v=np.load(C+'k4bild.npz')['VIS'].astype(float)
P={'K4':(600,600),'A':(1062,146),'B':(394,399),'C':(915,831),'D':(268,485),'E':(267,413),'F':(419,828),'G':(772,738),'H':(554,1005),'I':(154,508),'J':(398,1112),'K':(51,212)}
yy,xx=np.mgrid[-15:16,-15:16]; r=np.hypot(yy,xx); S={}
for n,(y,x) in P.items():
    b=v[y-30:y+31,x-30:x+31]; Y,X=np.mgrid[-30:31,-30:31]; R=np.hypot(Y,X); b=b-np.median(b[(R>15)&(R<28)])
    cy=cx=0.
    for _ in range(30):   # gewichteter Schwerpunkt (Gauss, sigma 1.5 px)
        w=b*np.exp(-((Y-cy)**2+(X-cx)**2)/(2*1.5**2)); s=w.sum(); cy+=1.0*((w*(Y-cy)).sum()/s)*2*.7; cx+=1.0*((w*(X-cx)).sum()/s)*2*.7
    c=nd.shift(b,(-cy,-cx),order=3)[15:46,15:46]; c=c/c[r<8].sum(); S[n]=c
    ring=(r>2.5)&(r<7); th=np.arctan2(yy,xx)
    L=c[ring&(abs(xx)>abs(yy))&(xx<0)].sum(); Re=c[ring&(abs(xx)>abs(yy))&(xx>0)].sum(); O=c[ring&(abs(yy)>=abs(xx))&(yy>0)].sum(); U=c[ring&(abs(yy)>=abs(xx))&(yy<0)].sum()
    print(n,'Schwerpunkt',round(cy,2),round(cx,2),'Hof links %.4f rechts %.4f oben %.4f unten %.4f'%(L,Re,O,U),'l/r %.2f'%(L/Re))
st=[n for n in S if n not in('K4',)]; psf=np.median([S[n] for n in st],0)
for n in S:
    ref=np.median([S[m] for m in st if m!=n],0); d=S[n]-ref
    print(n,'Rest |d| r<8: %.3f'%abs(d[r<8]).sum(),'Korrelation Hof %.3f'%np.corrcoef(S[n][(r>2)&(r<7)],ref[(r>2)&(r<7)])[0,1])
apply_figure_style(sizes=(11,10,9)); fig,ax=plt.subplots(1,3,figsize=(9,3.2))
f=lambda q:np.arcsinh(np.clip(q,0,None)/.0006)
for a,q,t in zip(ax,[S['K4'],psf],['K4','Mittel aus elf Sternen']): a.imshow(f(q),origin='lower',cmap='gray',vmin=0,vmax=6); a.set_title(t)
m=abs(S['K4']-psf).max(); ax[2].imshow(S['K4']-psf,origin='lower',cmap='RdBu_r',vmin=-.01,vmax=.01); ax[2].set_title('Unterschied')
for a in ax: a.set_xticks([]);a.set_yticks([])
fig.savefig(C+'form.png'); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C D E F G H I P T X Y _ a b c cx cy e f g h i m n prof q r s st t v w x x0 xx y yy", back=0)

# ── cell 38 · succeeded ────────────────────────────────────────────

import os, numpy as np
from scipy import ndimage as nd
C=os.environ['CS_WORKDIR']+'/.cache/'; v=np.load(C+'k4bild.npz')['VIS'].astype(float)
P={'K4':(600,600),'A':(1062,146),'B':(394,399),'C':(915,831),'D':(268,485),'E':(267,413),'F':(419,828),'G':(772,738),'H':(554,1005),'I':(154,508),'J':(398,1112),'K':(51,212),'P2':(575,626)}
Y,X=np.mgrid[-32:33,-32:33]
def prof(n,sect):
    y0,x0=P[n]; y1,x1=max(0,y0-45),max(0,x0-45); b=v[y1:y0+46,x1:x0+46]; yy,xx=np.mgrid[y1:y1+b.shape[0],x1:x1+b.shape[1]]
    cy,cx=float(y0),float(x0)
    for _ in range(40):
        w=b*np.exp(-((yy-cy)**2+(xx-cx)**2)/(2*1.5**2)); s=w.sum(); cy+=1.4*(w*(yy-cy)).sum()/s; cx+=1.4*(w*(xx-cx)).sum()/s
    dy,dx=yy-cy,xx-cx; r=np.hypot(dy,dx); m=sect(dy,dx)
    bgp=b[m&(r>22)&(r<32)]; bg=np.median(bgp); sd=1.4826*np.median(abs(bgp-bg))
    q=b-bg; core=q[r<2.5].sum()
    ann=lambda a,c:(q[m&(r>=a)&(r<c)].mean()*np.pi*(c*c-a*a)/core, sd/np.sqrt((m&(r>=a)&(r<c)).sum())*np.pi*(c*c-a*a)/core)
    return [ann(*t) for t in((2.5,5),(5,8),(8,12),(12,16))]
halves={'ganz':lambda y,x:np.ones_like(y,bool),'links/oben (weg von Galaxie u. Nachbar)':lambda y,x:(x<y)}
for h,f in halves.items():
    print('---',h,'  Licht je Ring relativ zum Kern r<2,5 px'); T={}
    for n in P: T[n]=prof(n,f)
    st=np.array([[a[0] for a in T[n]] for n in P if n not in('K4','P2')])
    print('Sterne Median',np.round(np.median(st,0),4),'min',np.round(st.min(0),4),'max',np.round(st.max(0),4))
    print('K4',[f'{a:.4f}±{e:.4f}' for a,e in T['K4']],'Rang unter 12:',[(int((st[:,i]>T['K4'][i][0]).sum())+1) for i in range(4)])
s2=lambda y,x:(y<-x)&(y<0)  # P2: untere linke Haelfte, abgewandt von der Galaxie rechts oben
print('--- P2, Seite links unten'); st=np.array([[a[0] for a in prof(n,s2)] for n in P if n not in('K4','P2')])
print('Sterne min',np.round(st.min(0),4),'max',np.round(st.max(0),4)); print('P2',[f'{a:.4f}±{e:.4f}' for a,e in prof('P2',s2)])
g=st*0
print('Vergleichsgalaxie (477,563):'); P['Gal']=(477,563); print([f'{a:.3f}' for a,e in prof('Gal',s2)])

