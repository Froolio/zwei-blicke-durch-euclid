#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 00:35 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · succeeded ─────────────────────────────────────────────

import urllib.request,re,os,numpy as np
from concurrent.futures import ThreadPoolExecutor
B='https://nasa-irsa-euclid-dr1.s3.amazonaws.com/'; C=os.environ['CS_WORKDIR']+'/.cache/'
RA,DE=90.91170419,-45.24553974
def rng(k,a,b):
    r=urllib.request.urlopen(urllib.request.Request(B+k,headers={'Range':f'bytes={a}-{b}'}),timeout=80); assert r.status==206; return r.read()
x=urllib.request.urlopen(f'{B}?list-type=2&prefix=dr1/MER/102024535/DECAM/',timeout=30).read().decode(); ks=re.findall('<Key>([^<]+)</Key>',x)
def cut(s,half=600):
    k=[q for q in ks if f'BGSUB-MOSAIC-DES-{s}_' in q and q.endswith('.fits')][0]; raw=rng(k,0,2880*12-1); h={}; i=0
    while True:
        c=raw[i:i+80].decode('ascii'); i+=80
        if c.startswith('END'): break
        if c[8:10]=='= ': h[c[:8].strip()]=c[10:].split('/')[0].strip().strip("'").strip()
    off=-(-i//2880)*2880; f=lambda q:float(h[q]); nx=int(h['NAXIS1'])
    a0,d0=np.radians([f('CRVAL1'),f('CRVAL2')]); a,d=np.radians([RA,DE]); D=np.sin(d)*np.sin(d0)+np.cos(d)*np.cos(d0)*np.cos(a-a0)
    xi=np.degrees(np.cos(d)*np.sin(a-a0)/D); et=np.degrees((np.sin(d)*np.cos(d0)-np.cos(d)*np.sin(d0)*np.cos(a-a0))/D)
    c1=f('CD1_1') if 'CD1_1' in h else f('CDELT1'); c2=f('CD2_2') if 'CD2_2' in h else f('CDELT2')
    X=int(round(xi/c1+f('CRPIX1')-1)); Y=int(round(et/c2+f('CRPIX2')-1)); P=np.array_split(np.arange(Y-half,Y+half+1),4)
    im=np.vstack([np.frombuffer(rng(k,off+int(p[0])*nx*4,off+(int(p[-1])+1)*nx*4-1),dtype='>f4').reshape(len(p),nx)[:,X-half:X+half+1].astype('f4') for p in P])
    return s,im,h.get('MAGZERO'),k.split('/')[-1],{q:v for q,v in h.items() if q in('FILTER','INSTRUME','TELESCOP','DATE-OBS','MJD-OBS')}
with ThreadPoolExecutor(4) as ex: R=list(ex.map(cut,'GRIZ'))
yy,xx=np.mgrid[-600:601,-600:601]; r=np.hypot(yy,xx); o={}
for s,im,z,k,h in R:
    b=np.median(im[(r>25)&(r<30)]); F=(im[r<=12]-b).sum(); s0=im[590:611,590:611]; j=np.unravel_index(s0.argmax(),s0.shape); rs=np.arange(1,25); cg=np.array([(im[r<q]-b).sum() for q in rs]); print(s,'zp',z,'mag(1,2")',round(float(z)-2.5*np.log10(F),2),'Versatz',j[1]-10,j[0]-10,h); o[s]=im; o['zp'+s]=float(z)
np.savez_compressed(C+'k4decam.npz',**o)
for b in ('nasa-irsa-wise','nasa-irsa-2mass','nasa-irsa-spherex'):
    for reg in ('us-west-2','us-east-1'):
        try:
            t=urllib.request.urlopen(f'https://{b}.s3.{reg}.amazonaws.com/?list-type=2&delimiter=/&max-keys=50',timeout=20).read().decode(); print(b,reg,re.findall('<Prefix>([^<]+)</Prefix>',t)); break
        except Exception as e: print(b,reg,str(e)[:90])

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
__variables__(keep=0, names="C DE F RA b h im j k o r s t xx yy", back=0)

# ── cell 2 · succeeded ─────────────────────────────────────────────

import urllib.request,re,os,io,gzip,numpy as np
W='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/'; C=os.environ['CS_WORKDIR']+'/.cache/'; RA,DE=90.91170419,-45.24553974
def ls(p):
    t=urllib.request.urlopen(f'{W}?list-type=2&prefix={p}&delimiter=/&max-keys=1000',timeout=30).read().decode()
    return [q for q in re.findall('<Prefix>([^<]+)</Prefix>',t) if q!=p],re.findall('<Key>([^<]+)</Key>',t)
base='wise/allwise/images/p3am_cdd/09/'
a,_=ls(base); a=[q for q in a if re.search(r'/09(0|1)\d/$',q)]; print(a)
T=[]
for q in a: T+=ls(q)[0]
def cd(t):
    m=re.search(r'/(\d{4})([mp])(\d{3})_',t); return int(m[1])/10,(-1 if m[2]=='m' else 1)*int(m[3])/10
T=[t for t in T if abs((cd(t)[0]-RA)*np.cos(np.radians(DE)))<.8 and abs(cd(t)[1]-DE)<.8]; print(T)
t=min(T,key=lambda t:max(abs((cd(t)[0]-RA)*np.cos(np.radians(DE))),abs(cd(t)[1]-DE))); K=ls(t)[1]; print(t,[k.split('/')[-1] for k in K])
o={}
for b in (1,2,3,4):
    k=[q for q in K if re.search(rf'-w{b}-int-3\.fits(\.gz)?$',q)][0]; raw=urllib.request.urlopen(W+k,timeout=80).read()
    if raw[:2]==b'\x1f\x8b': raw=gzip.decompress(raw)
    h={}; i=0
    while True:
        c=raw[i:i+80].decode('ascii'); i+=80
        if c.startswith('END'): break
        if c[8:10]=='= ': h[c[:8].strip()]=c[10:].split('/')[0].strip().strip("'").strip()
    off=-(-i//2880)*2880; nx,ny=int(h['NAXIS1']),int(h['NAXIS2']); im=np.frombuffer(raw,dtype={'-32':'>f4','-64':'>f8'}[h['BITPIX']],count=nx*ny,offset=off).reshape(ny,nx).astype('f4')
    f=lambda q:float(h[q]); a0,d0=np.radians([f('CRVAL1'),f('CRVAL2')]); a_,d=np.radians([RA,DE]); D=np.sin(d)*np.sin(d0)+np.cos(d)*np.cos(d0)*np.cos(a_-a0)
    xi=np.degrees(np.cos(d)*np.sin(a_-a0)/D); et=np.degrees((np.sin(d)*np.cos(d0)-np.cos(d)*np.sin(d0)*np.cos(a_-a0))/D)
    X=xi/f('CDELT1')+f('CRPIX1')-1; Y=et/f('CDELT2')+f('CRPIX2')-1; xi0,yi0=int(round(X)),int(round(Y)); s=im[yi0-60:yi0+61,xi0-60:xi0+61]
    yy,xx=np.mgrid[-60:61,-60:61]; r=np.hypot(yy-(Y-yi0),xx-(X-xi0)); bg=np.median(s[(r>36)&(r<52)]); mad=1.4826*np.median(abs(s[(r>36)&(r<52)]-bg)); n=r<=6; F=(s[n]-bg).sum(); m=s[55:66,55:66]; j=np.unravel_index(m.argmax(),m.shape)
    print(f'W{b}',h['CTYPE1'],h.get('CROTA2'),h['CDELT1'],h.get('MAGZP'),'Pixel',round(X,2),round(Y,2),'mag 8.25"',round(f('MAGZP')-2.5*np.log10(F),2) if F>0 else 'neg','Spitze/Rauschen',round((s[60,60]-bg)/mad,1),'Hellster Punkt Versatz',j[1]-5-(X-xi0),j[0]-5-(Y-yi0),h.get('DATE-OBS'),h.get('MIDOBS'))
    o[f'W{b}']=s; o[f'off{b}']=np.array([X-xi0,Y-yi0])
np.savez_compressed(C+'k4wise.npz',**o)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="DE K RA W b c d f i k n o s t z", back=0)

# ── cell 3 · succeeded ─────────────────────────────────────────────

import urllib.request,re,math,io,numpy as np
try: import pyarrow.parquet as pq; print('pyarrow da')
except ImportError: print('kein pyarrow'); raise
W='https://nasa-irsa-wise.s3.us-west-2.amazonaws.com/'; RA,DE=90.91170419,-45.24553974
def nest(ns,ra,de):
    z=math.sin(math.radians(de)); tt=(ra%360)/90; za=abs(z)
    if za<=2/3:
        t1=ns*(.5+tt); t2=ns*z*.75; jp=int(t1-t2); jm=int(t1+t2); ifp=jp//ns; ifm=jm//ns; f=(ifp|4) if ifp==ifm else (ifp if ifp<ifm else ifm+8); ix=jm&(ns-1); iy=ns-(jp&(ns-1))-1
    else:
        nt=min(int(tt),3); tp=tt-nt; t=ns*math.sqrt(3*(1-za)); jp=min(int(tp*t),ns-1); jm=min(int((1-tp)*t),ns-1)
        if z>=0: f=nt; ix=ns-jm-1; iy=ns-jp-1
        else: f=nt+8; ix=jp; iy=jm
    p=0
    for i in range(16): p|=((ix>>i)&1)<<(2*i)|((iy>>i)&1)<<(2*i+1)
    return f*ns*ns+p
k5=nest(32,RA,DE); k0=k5>>10; print(k0,k5)
P='wise/allwise/catalogs/p3as_psd/healpix_k5/wise-allwise.parquet/'
t=urllib.request.urlopen(f'{W}?list-type=2&prefix={P}healpix_k0={k0}/healpix_k5={k5}/',timeout=30).read().decode(); K=list(zip(re.findall('<Key>([^<]+)</Key>',t),re.findall('<Size>([^<]+)</Size>',t))); print(K)
class H(io.RawIOBase):
    def __init__(s,u,n): s.u=u;s.n=n;s.p=0
    def readable(s): return True
    def seekable(s): return True
    def seek(s,o,w=0): s.p=o if w==0 else s.p+o if w==1 else s.n+o; return s.p
    def tell(s): return s.p
    def readinto(s,b):
        n=min(len(b),s.n-s.p)
        if n<=0: return 0
        d=urllib.request.urlopen(urllib.request.Request(s.u,headers={'Range':f'bytes={s.p}-{s.p+n-1}'}),timeout=80).read(); b[:len(d)]=d; s.p+=len(d); return len(d)
want=['designation','ra','dec','w1mpro','w1sigmpro','w1snr','w2mpro','w2sigmpro','w2snr','w3mpro','w3sigmpro','w3snr','w4mpro','w4sigmpro','w4snr','cc_flags','ext_flg','ph_qual','var_flg','nb','na','w1rchi2']
for k,n in K:
    f=pq.ParquetFile(io.BufferedReader(H(W+k,int(n)),1<<20)); 
    for g in range(f.num_row_groups):
        c=f.read_row_group(g,columns=['ra','dec']).to_pydict(); ra=np.array(c['ra']); de=np.array(c['dec']); s=np.hypot((ra-RA)*math.cos(math.radians(DE)),de-DE)*3600; i=np.where(s<25)[0]
        if len(i):
            d=f.read_row_group(g,columns=[w for w in want if w in f.schema_arrow.names]).to_pandas().iloc[i].assign(sep=s[i]).sort_values('sep'); print(d.T.to_string())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C D H R W X Y a b c d e ex f g h im k m n off q r s t x xx yy", back=0)

# ── cell 4 · succeeded ─────────────────────────────────────────────

import os,numpy as np
from scipy import ndimage as nd
from scipy.optimize import curve_fit
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib.pyplot as plt
C=os.environ['CS_WORKDIR']+'/.cache/'; e=np.load(C+'k4bild.npz'); g=np.load(C+'k4decam.npz'); w=np.load(C+'k4wise.npz')
# Lage des Flecks: x = nach Westen (rechts), y = nach Norden, in Bogensekunden ab K4
FW={1:6.1,2:6.4,3:6.5,4:12.0}
def fit(b,x0,y0,rad=8):
    s=w[f'W{b}']; ox,oy=w[f'off{b}']; yy,xx=np.mgrid[-60:61,-60:61]; X=(xx-ox)*1.375; Y=(yy-oy)*1.375; m=np.hypot(X-x0,Y-y0)<(rad if b<4 else 14); sg=FW[b]/2.355
    f=lambda c,a,x,y,k:a*np.exp(-((c[0]-x)**2+(c[1]-y)**2)/2/sg**2)+k
    try: p,q=curve_fit(f,(X[m],Y[m]),s[m],p0=[s[m].max()-np.median(s),x0,y0,np.median(s)]); return p,np.sqrt(np.diag(q))
    except RuntimeError: return None,None
for b in FW:
    p,q=fit(b,1,0); print(f'W{b} Fleck: {p[1]:.2f}±{q[1]:.2f}" West, {p[2]:.2f}±{q[2]:.2f}" Nord')
# Kontrolle: Lage heller, freistehender Quellen Euclid-H gegen W1/W2
H=nd.gaussian_filter(e['H']-np.median(e['H']),2); pk=(H==nd.maximum_filter(H,61))&(H>np.sort(H.ravel())[-4000]); ys,xs=np.where(pk); D={1:[],2:[]}
for y,x in zip(ys,xs):
    X,Y=(x-600)/10,(y-600)/10
    if np.hypot(X,Y)<9 or max(abs(X),abs(Y))>55: continue
    for b in (1,2):
        p,q=fit(b,X,Y,6)
        if p is not None and p[0]/max(q[0],1e-9)>12 and np.hypot(p[1]-X,p[2]-Y)<3: D[b].append((p[1]-X,p[2]-Y))
for b in D: a=np.array(D[b]); print(f'Kontrolle W{b}: n={len(a)}',np.round(np.median(a,0),2) if len(a) else '', np.round(a,2).tolist())
# Bilder
def comp(R,G,B,L,a,b,sat=.8):
    S=np.dstack([np.clip(q,0,None)+a*.6 for q in (R,G,B)]); S=(S/S.max(2,keepdims=True))**sat
    return np.clip(S*(np.clip(np.arcsinh(np.clip(L,0,None)/a)/np.arcsinh(b/a),0,1)**1.15)[...,None],0,1)
Z={'VIS':24.5,'Y':29.8,'J':30.1,'H':30.0}; fl={b:e[b]*10**(-0.4*(Z[b]-24.5)) for b in Z}; fl={b:fl[b]-np.median(fl[b]) for b in fl}; V=fl['VIS']
R=np.clip(nd.gaussian_filter(fl['H'],.6),0,None)+.004; G=np.clip(nd.gaussian_filter(fl['Y'],.6),0,None)+.004; Bl=np.clip(nd.gaussian_filter(V,1.7),0,None)+.004
S=np.dstack([R*.55,G*.65,Bl]); S=(S/S.max(2,keepdims=True))**.8; L=V*.6+.2*(fl['Y']+fl['H'])/2
E=np.clip(S*np.clip(np.arcsinh(np.clip(L,0,None)/.006)/np.arcsinh(2.5/.006),0,1)[...,None]**1.15,0,1)
d={b:nd.gaussian_filter(g[b]-np.median(g[b]),1.5) for b in 'GRIZ'}; sg=1.4826*np.median(abs(d['R'])); print('Rauschen DECam r',sg,'Spitze',d['R'][600,600])
DC=comp(d['I']*.75,d['R'],d['G']*1.35,(d['G']+d['R']+d['I'])/3,2*sg,max(d['R'][595:606,595:606].max()*1.6,40*sg))
u={b:nd.zoom(w[f'W{b}']-np.median(w[f'W{b}']),4,order=3) for b in (1,2,3)}; n={b:1.4826*np.median(abs(w[f'W{b}']-np.median(w[f'W{b}']))) for b in (1,2,3)}
pkv={b:(w[f'W{b}']-np.median(w[f'W{b}']))[55:66,55:66].max() for b in (1,2,3)}; q={b:np.clip(u[b]/pkv[b],0,None) for b in (1,2,3)}; print('W-Spitzen',pkv,'Rauschen',n)
W=comp(q[3]*.9,q[2]*.8,q[1]*.8,(q[1]+q[2]+.5*q[3])/2.5,.12,1.1,.9)
apply_figure_style(sizes=(11,10,9)); fig,ax=plt.subplots(1,3,figsize=(7.2,2.75)); fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.01,wspace=.04); h=15
ox,oy=w['off1']; px=1.375*121/484; x0=(-60.5-ox)*1.375; y0=(-60.5-oy)*1.375
for a,im,t,ex in ((ax[0],DC,'Chile, vom Boden',(-60.05,60.05)*2),(ax[1],E,'Euclid',(-60.05,60.05)*2),(ax[2],W,'WISE, fernes Infrarot',(x0,x0+121*1.375,y0,y0+121*1.375))):
    a.imshow(im,origin='lower',extent=ex,interpolation='nearest'); a.set_xlim(-h,h); a.set_ylim(-h,h); a.set_xticks([]); a.set_yticks([]); a.set_title(t)
    for s in a.spines.values(): s.set_visible(False)
    a.plot([-13.8,-8.8],[-13.5,-13.5],color='w',lw=2,solid_capstyle='butt'); a.text(-13.8,-12.8,'5″',color='w',ha='left',va='bottom')
    a.annotate('K4',(-.8,.8),(-6.5,7),color='w',ha='center',va='center',arrowprops=dict(arrowstyle='-',color='w',lw=1.2))
# Shows: abb_k4_teleskope.png: K4 in drei Teleskopen, drei Himmelsausschnitte gleicher Größe: DECam in Chile, Euclid, WISE. Bei WISE verschmilzt K4 mit seinen Nachbarn zu einem Fleck.
# Methods:
# 1. Ausschnitte mittig auf der Katalogposition von K4: DECam-Mosaik (g, r, i) und Euclid-Mosaik (VIS, Y, H) aus Euclid DR1, WISE-Himmelsatlas (Bänder 1, 2 und 3) aus AllWISE.
# 2. Falschfarben je Teleskop: kurze Wellenlängen blau, lange rot; die Farben sind zwischen den drei Bildern nicht vergleichbar.
# 3. DECam leicht geglättet, WISE auf ein feineres Raster umgerechnet; Helligkeit überall gestaucht (arcsinh). Norden oben, Osten links.
os.makedirs('abb',exist_ok=True); fig.savefig('abb/abb_k4_teleskope.png'); check_figure(fig,'abb/abb_k4_teleskope.png',final_width_in=7.2,min_pt=8); plt.close(fig)

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="B C DC E G H L P R S V W Y Z _ a ax b bg c comp e ex f fig fl g h i im k n o ox oy pk q r raw s sg t u w x x0 xs xx y y0 ys yy z", back=0)

# ── cell 5 · succeeded ─────────────────────────────────────────────

import os,numpy as np
from scipy import ndimage as nd
exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
import matplotlib.pyplot as plt
C=os.environ['CS_WORKDIR']+'/.cache/'; e=np.load(C+'k4bild.npz'); g=np.load(C+'k4decam.npz'); w=np.load(C+'k4wise.npz')
def cen(im,x,y,sg=5):
    x0,y0=x,y
    for _ in range(40):
        yy,xx=np.mgrid[int(y0)-15:int(y0)+16,int(x0)-15:int(x0)+16]; s=im[yy,xx]; G=np.exp(-((xx-x)**2+(yy-y)**2)/2/sg**2)*s; x+=2*((G*xx).sum()/G.sum()-x); y+=2*((G*yy).sum()/G.sum()-y)
    return x,y
V=e['VIS']-np.median(e['VIS']); vs=nd.gaussian_filter(V,2); pk=(vs==nd.maximum_filter(vs,41))&(vs>np.sort(vs.ravel())[-6000]); ys,xs=np.where(pk); P=[(600,600)]+[(x,y) for y,x in zip(ys,xs) if 40<x<1160 and 40<y<1160 and np.hypot(x-600,y-600)>60]
o=[]
for x,y in P:
    r=[]
    for b in 'GRIZ':
        im=g[b]-np.median(g[b]); a,c=cen(im,float(x),float(y)); r+=[(a-x)/10,(c-y)/10]
    o.append(r)
o=np.array(o); ok=np.all(np.abs(o)<.6,axis=1); print('Versatz gegen Euclid in Bogensekunden (West,Nord) für g r i z; K4:',np.round(o[0],3)); print('Vergleichsquellen n',ok[1:].sum(),'Median',np.round(np.median(o[1:][ok[1:]],0),3),'Streuung',np.round(o[1:][ok[1:]].std(0),3))
fl={}; Z={'VIS':24.5,'Y':29.8,'J':30.1,'H':30.0}
def comp(R,G,B,L,a,b,sat=.8):
    S=np.dstack([np.clip(q,0,None)+a*.6 for q in (R,G,B)]); S=(S/S.max(2,keepdims=True))**sat
    return np.clip(S*(np.clip(np.arcsinh(np.clip(L,0,None)/a)/np.arcsinh(b/a),0,1)**1.15)[...,None],0,1)
fl={b:e[b]*10**(-0.4*(Z[b]-24.5)) for b in Z}; fl={b:fl[b]-np.median(fl[b]) for b in fl}; V=fl['VIS']
S=np.dstack([(np.clip(nd.gaussian_filter(fl['H'],.6),0,None)+.004)*.55,(np.clip(nd.gaussian_filter(fl['Y'],.6),0,None)+.004)*.65,np.clip(nd.gaussian_filter(V,1.7),0,None)+.004]); S=(S/S.max(2,keepdims=True))**.8; L=V*.6+.2*(fl['Y']+fl['H'])/2
E=np.clip(S*np.clip(np.arcsinh(np.clip(L,0,None)/.006)/np.arcsinh(2.5/.006),0,1)[...,None]**1.15,0,1)
raw={b:g[b]-np.median(g[b]) for b in 'GRI'}; c={b:nd.gaussian_filter(raw[b],5) for b in 'GRI'}; l=nd.gaussian_filter(sum(raw.values())/3,1.5); s5=1.4826*np.median(abs(c['R'])); sl=1.4826*np.median(abs(l))
S=np.dstack([np.clip(q,0,None)+2*s5 for q in (c['I']*.75,c['R'],c['G']*1.35)]); S=(S/S.max(2,keepdims=True))**1.0; DC=np.clip(S*(np.clip(np.arcsinh(np.clip(l,0,None)/(2*sl))/np.arcsinh(max(l[595:606,595:606].max()*1.6,40*sl)/(2*sl)),0,1)**1.15)[...,None],0,1)
bg={b:w[f'W{b}']-np.median(w[f'W{b}']) for b in (1,2,3)}; u={b:np.clip(nd.zoom(bg[b],4,order=3)/bg[b][55:66,55:66].max(),0,None) for b in bg}
W=comp(u[3]*.9,u[2]*.8,u[1]*.8,(u[1]+u[2]+.5*u[3])/2.5,.12,1.1,.9)
apply_figure_style(sizes=(11,10,9)); fig,ax=plt.subplots(1,3,figsize=(7.2,2.75)); fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.01,wspace=.04); h=15
ox,oy=w['off1']; x0=(-60.5-ox)*1.375; y0=(-60.5-oy)*1.375
for i,(a,im,t,ex) in enumerate(((ax[0],DC,'Teleskop in Chile',(-60.05,60.05)*2),(ax[1],E,'Euclid',(-60.05,60.05)*2),(ax[2],W,'WISE, Wärmestrahlung',(x0,x0+121*1.375,y0,y0+121*1.375)))):
    a.imshow(im,origin='lower',extent=ex,interpolation='nearest'); a.set_xlim(-h,h); a.set_ylim(-h,h); a.set_xticks([]); a.set_yticks([]); a.set_title(t)
    for s in a.spines.values(): s.set_visible(False)
    a.plot([-13.8,-8.8],[-13.5,-13.5],color='w',lw=2,solid_capstyle='butt'); a.text(-13.8,-12.8,'5″',color='w',ha='left',va='bottom')
    q=0 if i==2 else -.8; a.annotate('K4',(q,-q),(-6.5,7),color='w',ha='center',va='center',arrowprops=dict(arrowstyle='-',color='w',lw=1.2,shrinkB=3 if i==2 else 2))
    if i==2: a.plot(0,0,'o',ms=6,mfc='none',mec='k',mew=1.2)
# Shows: abb_k4_teleskope.png: K4 in drei Teleskopen, drei gleich große Himmelsausschnitte: DECam in Chile, Euclid, WISE. Bei WISE verschmilzt K4 mit den Nachbarn; der Fleck rückt vom kürzesten zum dritten Infrarotband von 2,4 auf 0,6 Bogensekunden an K4 heran.
# Changed: Farbe im Chile-Bild stärker geglättet, Ort von K4 im WISE-Bild als Kreis markiert, Titel geändert.
# Methods:
# 1. Ausschnitte mittig auf der Katalogposition von K4: DECam-Mosaik (g, r, i) und Euclid-Mosaik (VIS, Y, H) aus Euclid DR1, WISE-Himmelsatlas (Bänder 1, 2 und 3) aus AllWISE.
# 2. Falschfarben je Teleskop: kurze Wellenlängen blau, lange rot; die Farben sind zwischen den drei Bildern nicht vergleichbar.
# 3. DECam-Farbe aus stärker geglätteten Bildern als die Schärfe; WISE auf ein feineres Raster umgerechnet; Helligkeit überall gestaucht (arcsinh).
# 4. Norden oben, Osten links; der Kreis im WISE-Bild ist die Euclid-Position von K4.
fig.savefig('abb/abb_k4_teleskope.png'); check_figure(fig,'abb/abb_k4_teleskope.png',final_width_in=7.2,min_pt=8); plt.close(fig)
import shutil; shutil.copy('abb/abb_k4_teleskope.png','ergebnisse/abbildungen/k4_drei_teleskope.png')

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C FW P R W X Y _ a b c e f fit i k m n o off ok ox oy p q ra rng s sg t w x x0 xx y y0 yy z", back=0)

# ── cell 6 · succeeded ─────────────────────────────────────────────

import os,json,numpy as np,pandas as pd
from scipy import ndimage as nd
from scipy.optimize import curve_fit
C=os.environ['CS_WORKDIR']+'/.cache/'; w=np.load(C+'k4wise.npz'); e=np.load(C+'k4bild.npz'); FW={1:6.1,2:6.4,3:6.5,4:12.0}; rng=np.random.default_rng(3); yy,xx=np.mgrid[-60:61,-60:61]
def fit(s,b,ox,oy,x0,y0,rad):
    X=(xx-ox)*1.375; Y=(yy-oy)*1.375; m=np.hypot(X-x0,Y-y0)<rad; sg=FW[b]/2.355; f=lambda c,a,x,y,k:a*np.exp(-((c[0]-x)**2+(c[1]-y)**2)/2/sg**2)+k
    try: return curve_fit(f,(X[m],Y[m]),s[m],p0=[s[m].max()-np.median(s),x0,y0,np.median(s)])[0]
    except RuntimeError: return None
R={}
for b in FW:
    s=w[f'W{b}'].astype(float); ox,oy=w[f'off{b}']; rad=8 if b<4 else 14; p=fit(s,b,ox,oy,1,0,rad); X=(xx-ox)*1.375; Y=(yy-oy)*1.375; o=[]
    for _ in range(600):   # gleich heller kuenstlicher Punkt an zufaelligen Stellen desselben Bildes
        x,y=rng.uniform(-55,55,2)
        if np.hypot(x,y)<20: continue
        q=fit(s+p[0]*np.exp(-((X-x)**2+(Y-y)**2)/2/(FW[b]/2.355)**2),b,ox,oy,x,y,rad)
        if q is not None: o.append(np.hypot(q[1]-x,q[2]-y))
    o=np.array(o); R[b]=np.percentile(o,[50,68,95]); print(f'W{b}: Abstand {np.hypot(p[1],p[2]):.2f}" Hoehe {p[0]:.2f}; Fehllage eingesetzter Punkte 50/68/95 %:',R[b].round(2),'n',len(o))
P='ergebnisse/messwerte/'; os.makedirs(P,exist_ok=True)
a=pd.read_pickle(C+'R.pkl'); a.to_csv(P+'EXP-006_spektren.csv',index=False); b=pd.read_pickle(C+'R2.pkl'); b.to_csv(P+'EXP-006b_spektren.csv',index=False); i=pd.read_pickle(C+'I.pkl'); i.to_csv(P+'EXP-006_eingesetzte_linien.csv',index=False)
x=pd.read_pickle(C+'EXP007.pkl'); k={'object_id':'object_id','ra':'ra','dec':'dec','spectype':'desi_typ','z':'desi_z','z_galaxy_candidates_spe_z_rank0':'euclid_z','z_galaxy_candidates_spe_z_prob_rank0':'euclid_wahrscheinlichkeit','lines_spe_line_flux_gf_rank0_halpha':'ha_fluss','lines_spe_line_snr_gf_rank0_halpha':'ha_sn_katalog','models_galaxy_spe_vel_disp_e_rank0':'breite_km_s','ng':'gute_pixel','s':'linientest_sn','ok':'richtig','best':'bestanden','frisch':'frisch'}; x[list(k)].rename(columns=k).to_csv(P+'EXP-007_spektren.csv',index=False)
print(a.columns.tolist(),b.columns.tolist(),i.columns.tolist()); t=json.load(open(C+'teil1.json')); json.dump(t,open(P+'EXP-004_ergebnis.json','w'),indent=1,ensure_ascii=False); print({q:(v if not isinstance(v,list) or len(str(v))<700 else '...') for q,v in t.items()})

