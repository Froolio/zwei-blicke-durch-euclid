#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 00:27 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · succeeded ─────────────────────────────────────────────

import os,io,re,time,urllib.request,numpy as np,pandas as pd,pyarrow.parquet as pq
from concurrent.futures import ThreadPoolExecutor
C=os.environ['CS_WORKDIR']+'/.cache/'; M=pd.read_pickle(C+'M.pkl').reset_index(drop=True)
z='z_galaxy_candidates_spe_z_rank0'; P='z_galaxy_candidates_spe_z_prob_rank0'; F='lines_spe_line_flux_gf_rank0_halpha'; S='lines_spe_line_snr_gf_rank0_halpha'; W=['models_galaxy_spe_vel_disp_e_rank0']
q=M[M[z].between(.9,1.6)&(M[P]>=.99)&(M[F]>2e-16)&(M[S]>3.5)]; ids=set(q.object_id)
def get(u,rng=None):
    for t in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={'Range':rng} if rng else {}),timeout=40).read()
        except Exception:
            if t==3: raise
            time.sleep(1+t)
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
B='https://nasa-irsa-euclid-q1.s3.amazonaws.com/'; H=[]; tok=''
while True:
    x=get(B+'?list-type=2&prefix=contributed/q1/merged_objects/hats/euclid_q1_merged_objects-hats/dataset/'+(f'&continuation-token={urllib.request.quote(tok)}' if tok else '')).decode(); H+=[(k,int(s)) for k,s in re.findall(r'<Key>([^<]*)</Key>.*?<Size>(\d+)</Size>',x) if 'Npix' in k]; m=re.search(r'<NextContinuationToken>([^<]*)',x)
    if not m: break
    tok=m[1]
bp=lambda k:(lambda m:int(m[2])//4**int(m[1]))(re.search(r'Norder=(\d+)/.*Npix=(\d+)',k)); H=[h for h in H if bp(h[0]) in (2,3)]; print(len(H),'Dateien',flush=True)
def scan(a):
    k,n=a; fo=RF(B+k,n); fo.load(n-6_000_000,n); p=pq.ParquetFile(fo,pre_buffer=False); md=p.metadata; g0=md.row_group(0); ix={g0.column(j).path_in_schema:j for j in range(md.num_columns)}; out=[]; cols=['object_id']+W
    for i in range(md.num_row_groups):
        g=md.row_group(i); s=[g.column(ix[c]).statistics for c in ('ra','dec')]
        if all(x is not None and x.has_min_max for x in s) and not ((q.ra>=s[0].min)&(q.ra<=s[0].max)&(q.dec>=s[1].min)&(q.dec<=s[1].max)).any(): continue
        for c in cols: e=g.column(ix[c]); o=min(e.dictionary_page_offset or e.data_page_offset,e.data_page_offset); fo.load(o,o+e.total_compressed_size)
        d=p.read_row_group(i,columns=cols,use_threads=False).to_pandas(); out.append(d[d.object_id.isin(ids)]); fo.c=fo.c[:1]
    return pd.concat(out) if out else None
t0=time.time()
with ThreadPoolExecutor(8) as ex: r=[x for x in ex.map(scan,H) if x is not None and len(x)]
V=pd.concat(r).drop_duplicates('object_id'); V.to_pickle(C+'V.pkl'); v=V[W[0]]; print(len(V),'von',len(q),round(time.time()-t0)); h,e=np.histogram(v,np.arange(-120,760,40)); print(list(zip(e[:-1].astype(int),h))); print(v.round(0).value_counts().head(6))
c=q.merge(V,on='object_id'); c['cls']=c.z_spe_class.astype(str).str.contains('galaxy'); w=c[W[0]]; seen=set(pd.read_pickle(C+'SP.pkl'))|set(pd.read_pickle(C+'SP2.pkl')); c['da']=c.object_id.isin(seen)
for n,m in (('S/N>3,5',c[S]>3.5),('S/N>5',c[S]>5)): m=m&c.cls&(w<679); print(n,'Rezept',m.sum(),'davon Spektrum da',(m&c.da).sum(),'P>=.999',(m&(c[P]>=.999)).sum())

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
__variables__(keep=0, names="B C F M P S V c e ex get h m n r t0 v x z", back=0)

# ── cell 2 · succeeded ─────────────────────────────────────────────

import os,io,re,time,urllib.request,warnings,numpy as np,pandas as pd
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor
from scipy.stats import beta
warnings.simplefilter('ignore'); C=os.environ['CS_WORKDIR']+'/.cache/'; M=pd.read_pickle(C+'M.pkl').reset_index(drop=True); V=pd.read_pickle(C+'V.pkl')
z='z_galaxy_candidates_spe_z_rank0'; P='z_galaxy_candidates_spe_z_prob_rank0'; F='lines_spe_line_flux_gf_rank0_halpha'; S='lines_spe_line_snr_gf_rank0_halpha'; vd='models_galaxy_spe_vel_disp_e_rank0'
Q=M.merge(V,on='object_id'); Q=Q[Q[z].between(.9,1.6)&(Q[P]>=.99)&(Q[F]>2e-16)&(Q[S]>3.5)&(Q[vd]<679)&Q.z_spe_class.astype(str).str.contains('galaxy')].copy(); print('Rezept',len(Q))
SP={**pd.read_pickle(C+'SP2.pkl'),**pd.read_pickle(C+'SP.pkl')}; alt=set(SP); want=set(Q.object_id.astype('int64'))-alt; print('zu holen',len(want))
B='https://nasa-irsa-euclid-q1.s3.amazonaws.com/'
def get(u):
    for t in range(4):
        try: return urllib.request.urlopen(u,timeout=60).read()
        except Exception:
            if t==3: raise
            time.sleep(1+t)
prim=fits.PrimaryHDU().header.tostring().encode()
def parse(b,o):
    s=b[o:o+72000//2880*2880]
    with fits.open(io.BytesIO(prim+s),ignore_missing_end=True) as h:
        x=h[2]
        if not isinstance(x,fits.BinTableHDU) or 'COMBINED1D' not in x.header['EXTNAME']: return None
        d=x.data; return {c:np.array(d[c]).astype(np.float32) for c in d.names},{k:x.header.get(k) for k in('WMIN','BINWIDTH','FSCALE','EXPTIME','LSF_SIG')}
def files(t):
    x=get(B+f'?list-type=2&prefix=q1/SIR/{t}/').decode(); assert 'IsTruncated>true' not in x; return [k for k in re.findall(r'<Key>([^<]*)</Key>',x) if k.endswith('.fits') and 'COMBSPEC' in k]
T=sorted(Q[Q.object_id.isin(want)].tileid.astype(int).unique())
with ThreadPoolExecutor(10) as ex: K=[k for x in ex.map(files,T) for k in x]
print(len(T),'Kacheln',len(K),'Dateien',flush=True)
def one(k):
    try: b=get(B+k)
    except Exception as e: return repr(e)[:150]
    out={}
    for m in re.finditer(rb'OBJ_ID  = +(-?\d+)',b):
        i=int(m[1])
        if i in want and i not in out:
            r=parse(b,m.start()//2880*2880)
            if r: out[i]=r
    return out
t0=time.time(); N={}; err=[]
with ThreadPoolExecutor(8) as ex:
    for j,x in enumerate(ex.map(one,K)):
        if isinstance(x,str): err.append(x)
        else: N.update(x)
        if j%200==0: print(j,len(N),round(time.time()-t0),flush=True)
pd.to_pickle(N,C+'SP3.pkl'); SP={**N,**SP}; print('neu',len(N),'Fehler',len(err),err[:2])
HA=.65646
def lies(r):
    d,h=r; m=d['MASK'].astype(int) if 'MASK' in d else d['QUALITY'].astype(int)*0; s=d['SIGNAL'].astype(float); v=d['VAR'].astype(float) if 'VAR' in d else d['UNCERTAINTY'].astype(float)**2
    return dict(wl=d['WAVELENGTH']/1e4,sig=s*(h['FSCALE']/1e-16),err=np.sqrt(np.clip(v,0,None))*(h['FSCALE']/1e-16),gut=(m%2==0)&(m<64)&np.isfinite(s))
def test(d,lam):
    fw=lam/380; a=np.abs(d['wl']-lam); k=(a<=fw)&d['gut']; b=d['gut']&(a>1.5*fw)&(a<6*fw)
    if k.sum()==0 or b.sum()<3: return np.nan
    s=d['sig']; c=np.median(s[b]); st=1.4826*np.median(np.abs(s[b]-c)); e=d['err'][k]
    if not(np.all(np.isfinite(e))&np.all(e>0)): e=np.full(k.sum(),st)
    e=np.sqrt(e**2+st**2); return float((s[k]-c).sum()/np.sqrt((e**2).sum()))
rows=[]
for _,g in Q.iterrows():
    i=int(g.object_id)
    if i not in SP: rows.append((i,0,np.nan)); continue
    d=lies(SP[i]); ng=int(d['gut'].sum()); rows.append((i,ng,test(d,HA*(1+g[z])) if ng>=300 else np.nan))
X=Q.merge(pd.DataFrame(rows,columns=['object_id','ng','s']),on='object_id'); X['ok']=((X[z]-X.z).abs()/(1+X.z)<.003)&(X.spectype!='STAR'); X['frisch']=~X.object_id.isin(alt); X['best']=X.s>=5; X.to_pickle(C+'EXP007.pkl')
print('Rezept richtig insgesamt',X.ok.sum(),'/',len(X),'| nur DESI-Galaxien',X[X.spectype=='GALAXY'].ok.agg(['sum','size']).tolist(),'| P>=.999',X[X[P]>=.999].ok.agg(['sum','size']).tolist())
def ci(k,n): return f"{k}/{n} = {100*k/n:.1f} % [{100*beta.ppf(.025,k,n-k+1) if k else 0:.1f}; {100*beta.ppf(.975,k+1,n-k) if k<n else 100:.1f}]" if n else '-'
def aus(x,n):
    y=x[x.s.notna()]; f=y[~y.best]; p=y[y.best]; print(f'\n== {n}: {len(x)} Eintraege, testbar {len(y)}'); print('vorher richtig',ci(int(y.ok.sum()),len(y))); print('F1 durchgefallen: falsch',ci(int((~f.ok).sum()),len(f))); print('F2 richtige verworfen',ci(int(f.ok.sum()),int(y.ok.sum()))); print('F3 falsche gefunden',ci(int((~f.ok).sum()),int((~y.ok).sum()))); print('nachher richtig',ci(int(p.ok.sum()),len(p)))
    rg=np.random.default_rng(7); a=y.ok.values; b=y.best.values; s=y[S].values; o=[]
    def diff(i): n=b[i].sum(); t=np.argsort(-s[i],kind='stable')[:n]; return a[i][b[i]].mean()-a[i][t].mean()
    if b.sum()<len(b): d0=diff(np.arange(len(y))); o=[diff(rg.integers(0,len(y),len(y))) for _ in range(10000)]; print('F4 Differenz zur strengeren S/N-Schwelle',round(100*d0,1),'Punkte',np.round(100*np.percentile(o,[2.5,97.5]),1))
aus(X,'alle'); aus(X[X.frisch],'frisch'); aus(X[~X.frisch],'schon gesehen'); aus(X[X[P]>=.999],'P>=0,999')
print('\nfalsche nach Typ und Test\n',pd.crosstab([X.ok,X.spectype],X.best)); print(X[(~X.ok)][['spectype','z',z,S,'s']].round(2).sort_values('s').to_string())

