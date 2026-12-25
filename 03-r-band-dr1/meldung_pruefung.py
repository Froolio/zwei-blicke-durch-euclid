#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 02:14 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · succeeded ─────────────────────────────────────────────
import os,re,urllib.parse,warnings; warnings.simplefilter('ignore')
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); exec(open(C+'/w9/scan9.py').read()); from astropy.io import fits; from astropy.wcs import WCS; from scipy.spatial import cKDTree
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
G=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec']); V=pd.read_parquet(C+'/w9/auswahl.parquet',columns=['ra','dec','tileid']); K=cKDTree(xyz(V.ra.values,V.dec.values))
s=G[G.phot_g_mean_mag.between(8,9)].reset_index(drop=True); d,i=K.query(xyz(s.ra.values,s.dec.values)); s['T']=V.tileid.values[i].astype(int); s=s[d<np.radians(120/3600)].sample(60,random_state=20261224).reset_index(drop=True)
BD={}
def dateien(T):
    o={}
    for f in ('GPC','HSC','MEGACAM','VIS'):
        x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=dr1/MER/{T}/{f}/',timeout=60).read().decode()
        for q in re.findall(r'<Key>([^<]*)</Key>',x):
            m=re.search(r'BGSUB-MOSAIC-(.+?)_TILE',q)
            if m and q.endswith('.fits'): o[m[1]]=q
    return o
def kopf(k):
    b=get(urllib.parse.quote(k),0,57600); j=0
    while not re.search(rb'(^|.{80})*?END {77}',b[j:j+2880]): j+=2880
    return fits.Header.fromstring(b[:j+2880].decode('ascii')),j+2880
n=2100; st=np.arange(-n,n+1,10)
with ThreadPoolExecutor(24) as ex: F=list(ex.map(dateien,s['T']))
print('Filter',pd.Series([k for f in F for k in f]).value_counts().to_dict())
J=[]; 
def vor(a):
    m,b=a; k=F[m][b]; H,o=kopf(k); x,y=WCS(H).wcs_world2pix(s.ra[m],s.dec[m],0); return m,b,k,o,int(round(float(x))),int(round(float(y))),H['NAXIS1'],H['NAXIS2']
with ThreadPoolExecutor(24) as ex: J=list(ex.map(vor,[(m,b) for m in range(len(s)) for b in F[m]]))
gut=[m for m in range(len(s)) if all(n<j[4]<j[6]-n-1 and n<j[5]<j[7]-n-1 for j in J if j[0]==m) and any(j[0]==m and 'CFIS-R' in j[1] for j in J)][:30]; J=[j for j in J if j[0] in gut]; print('Sterne',len(gut),'Bilder',len(J),flush=True)
def zeile(a):
    j,dy=a; m,b,k,o,x,y,nx,ny=j; q=o+4*((y+dy)*nx+x-n); return np.frombuffer(get(urllib.parse.quote(k),q,q+4*(2*n+1)),'>f4').astype('f4')
t=time.time(); R={}
with ThreadPoolExecutor(96) as ex:
    Z=list(ex.map(zeile,[(j,dy) for j in J for dy in st]))
for q,j in enumerate(J): R[(j[0],j[1])]=np.stack(Z[q*len(st):(q+1)*len(st)]).reshape(len(st),-1)[:, :2*n].reshape(len(st),2*n//10,10).mean(2)
print('geladen',round(time.time()-t)); pd.to_pickle((s,R),C+'/w9/pixel30.pkl')
c=len(st)//2; off=np.arange(-60,61); near=abs(off)<=8; far=abs(off)>=20; rows=[]
for (m,b),im in R.items():
    im=im[:420,:420]; im=np.where(im==0,np.nan,im); cc=210
    for arm in ('N','S','O','W'):
        A={'N':im[cc+120:cc+200],'S':im[cc-200:cc-120],'O':im[:,cc-200:cc-120].T,'W':im[:,cc+120:cc+200].T}[arm][:,cc-60:cc+61]
        p=np.nanmedian(A,axis=0); sg=1.48*np.nanmedian(abs(p[far]-np.nanmedian(p[far]))); rows.append((m,b,arm,(np.nanmax(p[near])-np.nanmedian(p[far]))/sg))
P=pd.DataFrame(rows,columns=['stern','filter','arm','sn']); P['r']=P.arm.map(dict(N='N-S',S='N-S',O='O-W',W='O-W')); P.to_csv(C+'/w9/pixel30.csv',index=False)
g=P.groupby(['filter','r']).sn.agg([('n','count'),('mit Streifen',lambda x:(x>5).sum()),('Median',lambda x:round(x.median(),1)),('90%',lambda x:round(x.quantile(.9),1))]); print(g.to_string())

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
__variables__(keep=0, names="C G c d enumerate im j q s t xyz", back=0)

# ── cell 2 · succeeded ─────────────────────────────────────────────
import os,numpy as np,pandas as pd
try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.lines import Line2D; from matplotlib.patches import Patch
apply_figure_style(sizes=(12,11,10)); C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); O=np.load(C+'/w9/abb.npz'); D=pd.read_parquet(C+'/w9/beispiel.parquet'); os.makedirs('meldung',exist_ok=True)
def bild(a,im,e):
    md=np.nanmedian(im); s=1.48*np.nanmedian(abs(im-md)); a.imshow(np.arcsinh((im-md)/s/3),origin='lower',cmap='gray_r',vmin=-.5,vmax=3.2,extent=e,interpolation='antialiased')
fig=plt.figure(figsize=(10,10.2),layout='constrained'); oben,unten=fig.subfigures(2,1,height_ratios=(1.05,1)); L=300; E=[-270,270,-270,270]
ax=oben.subplots(1,2,sharey=True)
for a,k,t in zip(ax,'NS',('a  North (CFIS r): 1081 stars, 8 < G < 9','b  South (DECam r): 1646 stars, 8 < G < 9')):
    im=a.imshow(100*O['f'+k],origin='lower',extent=[-L,L,-L,L],cmap='Blues',vmin=0,vmax=100); dx,dy=O['d'+k]; q=np.hypot(dx,dy)>60; r=np.random.default_rng(0).permutation(np.flatnonzero(q&(abs(dx)<L)&(abs(dy)<L)))[:6000]
    a.scatter(dx[r],dy[r],s=1.6,color='#D55E00',lw=0,rasterized=True); a.set_title(t); a.set(xlim=(-L,L),ylim=(-L,L),xlabel='East offset (arcsec)',xticks=[-300,-150,0,150,300],yticks=[-300,-150,0,150,300]); set_frame(a,'boxed')
ax[0].set_ylabel('North offset (arcsec)'); oben.colorbar(im,ax=ax,shrink=.8,label='Masked by effective coverage, WL (%)')
oben.legend(handles=[Line2D([],[],marker='o',ls='',color='#D55E00',ms=4,label='galaxy (VIS < 24) with r/VIS flux ratio > 2')],loc='outside lower center')
bx=unten.subplots(1,3); bild(bx[0],O['v'],E); bild(bx[1],O['r'],E); bild(bx[2],O['r'],E)
m=np.where(np.nan_to_num(O['mk'])<.5,1.,np.nan); bx[2].imshow(m,origin='lower',extent=E,cmap=matplotlib.colors.ListedColormap(['#3B78C2']),alpha=.45)
q=D[(D.rv>2)&D.eff]; bx[2].scatter(q.x,q.y,s=26,marker='o',facecolors='none',edgecolors='#D55E00',linewidths=1.3)
for a,t in zip(bx,('c  VIS','d  CFIS r','e  CFIS r with mask')):
    a.set_title(t); a.set(xlim=(-262,262),ylim=(-262,262),xticks=[],yticks=[]); set_frame(a,'boxed')
bx[0].plot([-240,-180],[-240,-240],color='k',lw=2.5); bx[0].text(-168,-240,"1 arcmin",va='center',bbox=dict(fc='white',ec='none',pad=1.5,alpha=.85)); bx[0].annotate('',xy=(-235,245),xytext=(-235,175),arrowprops=dict(arrowstyle='->',lw=1.6)); bx[0].text(-222,228,'N up, E left',va='center',bbox=dict(fc='white',ec='none',pad=1,alpha=.7))
unten.legend(handles=[Patch(fc='#3B78C2',alpha=.45,label='masked (weight < 0.5)'),Line2D([],[],marker='o',ls='',mfc='none',mec='#D55E00',mew=1.3,label='unmasked galaxy with r/VIS > 2')],loc='outside lower center',ncols=2)
# Shows: Amtliche Maske und verdorbene r-Werte um helle Sterne in Nord und Süd, darunter ein Beispielstern im Nordfeld. Maskenstreifen immer ost-westlich, Lichtstreifen im Norden nord-südlich.
# Methods:
# 1. Oben: Maskengewicht (WL) um Gaia-Sterne G 8 bis 9 übereinandergelegt; Punkte sind Galaxien mit r/VIS über 2 ab 60 Bogensekunden Abstand, höchstens 6000 gezeigt.
# 2. Unten: Ausschnitte der DR1-Mosaiken um den Stern RA 205,342°, Dec +74,485°, einer der stärksten Fälle.
# 3. Blau unten: Maskengewicht unter 0,5 oder ohne Eintrag.
fig.savefig('meldung/euclid_dr1_north_mask_orientation.png',dpi=200); check_figure(fig,'meldung/euclid_dr1_north_mask_orientation.png',final_width_in=10,min_pt=8); plt.close(fig)
# Beispielsterne
from scipy.spatial import cKDTree
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
Q=pd.read_parquet(C+'/w9/nord.parquet',columns=['ra','dec','vis','rv','eff']); Q=Q[(Q.vis>.912)&(Q.rv>2)&Q.eff]; G=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec']); s=G[G.phot_rp_mean_mag<10.3].reset_index(drop=True); T=cKDTree(xyz(Q.ra.values,Q.dec.values)); LL=T.query_ball_point(xyz(s.ra.values,s.dec.values),2*np.sin(np.radians(600/3600)/2)); ns=[];ew=[]
for j,l in enumerate(LL):
    l=np.asarray(l,int); x=((Q.ra.values[l]-s.ra[j]+180)%360-180)*3600*np.cos(np.radians(s.dec[j])); y=(Q.dec.values[l]-s.dec[j])*3600; ns.append(int(((abs(x)<10)&(abs(y)>30)).sum())); ew.append(int(((abs(y)<10)&(abs(x)>30)).sum()))
s['n_unmasked_rVIS_gt2_NS']=ns; s['n_unmasked_rVIS_gt2_EW']=ew; print('Sterne G_RP<10.3:',len(s),'mit NS>=3:',(s.iloc[:,-2]>=3).sum(),'EW>=3:',(s.iloc[:,-1]>=3).sum())
o=s.sort_values('n_unmasked_rVIS_gt2_NS',ascending=False).head(50)[['ra','dec','phot_g_mean_mag','phot_rp_mean_mag','n_unmasked_rVIS_gt2_NS','n_unmasked_rVIS_gt2_EW']].round(5); o.to_csv('meldung/example_stars_north.csv',index=False); print(o.head(5).to_string())

