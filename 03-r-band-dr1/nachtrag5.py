#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-24 03:10 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · succeeded ─────────────────────────────────────────────
import os,re,urllib.parse,warnings; warnings.simplefilter('ignore')
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); exec(open(C+'/w9/scan9.py').read()); from astropy.io import fits; from astropy.wcs import WCS; from scipy.spatial import cKDTree; from astropy_healpix import HEALPix; import astropy.units as U
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
G=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec']); V=pd.read_parquet(C+'/w9/auswahl.parquet',columns=['ra','dec','tileid','gr']); V=V[(V.gr=='N')&V.tileid.notna()]; print('Kachelsuche nur mit Zufallsgalaxien:',len(V)); K=cKDTree(xyz(V.ra.values,V.dec.values))
px=np.unique(np.concatenate([np.load(f'{C}/w9/mask_WL_{i}.npz')['pix'] for i in range(4)])); s=G[G.phot_g_mean_mag.between(8,9)].reset_index(drop=True); h=HEALPix(16384,order='nested'); s=s[np.isin(h.lonlat_to_healpix(s.ra.values*U.deg,s.dec.values*U.deg),px)].reset_index(drop=True); print('Sterne G 8-9 mit Maskeneintrag:',len(s))
s=s.sample(150,random_state=20261226).reset_index(drop=True); d,i=K.query(xyz(s.ra.values,s.dec.values)); s['T']=V.tileid.values[i].astype(int); s['d']=np.degrees(d)*60; print('Abstand zur Suchgalaxie (Bogenmin) Median/max',s.d.median().round(2),s.d.max().round(2),'über 10:',(s.d>10).sum())
def dateien(T):
    o={}
    for f in ('GPC','HSC','MEGACAM'):
        x=urllib.request.urlopen(f'https://{B}.s3.amazonaws.com/?list-type=2&prefix=dr1/MER/{T}/{f}/',timeout=60).read().decode()
        for q in re.findall(r'<Key>([^<]*)</Key>',x):
            m=re.search(r'BGSUB-MOSAIC-(CFIS-R|WISHES-G|WISHES-Z|PANSTARRS-I)_TILE',q)
            if m and q.endswith('.fits'): o[m[1]]=q
    return o
def kopf(k):
    b=get(urllib.parse.quote(k),0,57600); j=0
    while not re.search(rb'(^|.{80})*?END {77}',b[j:j+2880]): j+=2880
    return fits.Header.fromstring(b[:j+2880].decode('ascii')),j+2880
n=2100; st=np.arange(-n,n+1,10)
with ThreadPoolExecutor(24) as ex: F=list(ex.map(dateien,s['T']))
def vor(a):
    m,b=a; k=F[m][b]; H,o=kopf(k); x,y=WCS(H).wcs_world2pix(s.ra[m],s.dec[m],0); return m,b,k,o,int(round(float(x))),int(round(float(y))),H['NAXIS1'],H['NAXIS2']
with ThreadPoolExecutor(24) as ex: J=list(ex.map(vor,[(m,b) for m in range(len(s)) for b in F[m]]))
grund={}
for m in range(len(s)):
    jj=[j for j in J if j[0]==m]; grund[m]='fern' if s.d[m]>10 else 'kein r-Bild' if not any(j[1]=='CFIS-R' for j in jj) else 'Rand' if not all(n<j[4]<j[6]-n-1 and n<j[5]<j[7]-n-1 for j in jj) else 'gut'
print('Auslese von 150:',pd.Series(grund).value_counts().to_dict()); gut=[m for m in range(len(s)) if grund[m]=='gut'][:60]; J=[j for j in J if j[0] in gut]; print('Sterne',len(gut),'Bilder',len(J),flush=True)
def zeile(a):
    j,dy=a; m,b,k,o,x,y,nx,ny=j; q=o+4*((y+dy)*nx+x-n); return np.frombuffer(get(urllib.parse.quote(k),q,q+4*(2*n+1)),'>f4').astype('f4')[:2*n].reshape(-1,10).mean(1)
t=time.time(); R={}
with ThreadPoolExecutor(96) as ex: Z=list(ex.map(zeile,[(j,dy) for j in J for dy in st]))
for q,j in enumerate(J): R[(j[0],j[1])]=np.stack(Z[q*len(st):(q+1)*len(st)])
print('geladen',round(time.time()-t)); pd.to_pickle((s,R),C+'/w9/pixel60.pkl')
off=np.arange(-60,61); near=abs(off)<=8; far=abs(off)>=20; rows=[]; cc=210
for (m,b),im in R.items():
    im=im[:420,:420]; im=np.where(im==0,np.nan,im)
    for arm in ('N','S','O','W'):
        A={'N':im[cc+120:cc+200],'S':im[cc-200:cc-120],'O':im[:,cc-200:cc-120].T,'W':im[:,cc+120:cc+200].T}[arm][:,cc-60:cc+61]
        p=np.nanmedian(A,axis=0); sg=1.48*np.nanmedian(abs(p[far]-np.nanmedian(p[far]))); rows.append((m,s.ra[m],s.dec[m],b,arm,(np.nanmax(p[near])-np.nanmedian(p[far]))/sg))
P=pd.DataFrame(rows,columns=['stern','ra','dec','filter','arm','sn']); P['r']=P.arm.map(dict(N='N-S',S='N-S',O='O-W',W='O-W')); P.to_csv(C+'/w9/pixel60.csv',index=False); print('ohne Wert',P.sn.isna().sum())
print(P.groupby(['filter','r']).sn.agg([('n','count'),('mit Streifen',lambda x:(x>5).sum()),('Median',lambda x:round(x.median(),1)),('90%',lambda x:round(x.quantile(.9),1))]).to_string()); r=P[(P['filter']=='CFIS-R')]; print('Sterne mit r-Streifen auf mind. einer Seite',r[r.sn>5].groupby('r').stern.nunique().to_dict())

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
__variables__(keep=0, names="C G h i im j p q r s xyz", back=0)

# ── cell 2 · succeeded ─────────────────────────────────────────────
import os,numpy as np,pandas as pd,astropy.units as U
from scipy.spatial import cKDTree; from astropy_healpix import HEALPix
C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); h=HEALPix(16384,order='nested')
z=[np.load(f'{C}/w9/mask_WL_{i}.npz') for i in range(4)]; p=np.concatenate([q['pix'] for q in z]); w=np.concatenate([q['wt'] for q in z]); o=np.argsort(p,kind='stable'); p,w=p[o],w[o]
def wert(ra,de):
    q=h.lonlat_to_healpix(ra*U.deg,de*U.deg); k=np.searchsorted(p,q); k[k==len(p)]=0; return np.where(p[k]==q,w[k],np.nan)
G=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec']); s=G[G.phot_g_mean_mag.between(8,9)].reset_index(drop=True); s=s[~np.isnan(wert(s.ra.values,s.dec.values))].reset_index(drop=True); s=s.sample(min(len(s),2000),random_state=0).reset_index(drop=True); print('Sterne',len(s))
X=pd.read_parquet(C+'/w9/nord.parquet',columns=['ra','dec','vis','rv','eff']); X=X[(X.vis>.912)&(X.rv>2)].reset_index(drop=True)
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
L=cKDTree(xyz(X.ra.values,X.dec.values)).query_ball_point(xyz(s.ra.values,s.dec.values),2*np.sin(np.radians(430/3600)/2)); j=np.repeat(np.arange(len(s)),[len(l) for l in L]); i=np.concatenate([np.asarray(l,int) for l in L if l]); dx=((X.ra.values[i]-s.ra.values[j]+180)%360-180)*3600*np.cos(np.radians(s.dec.values[j])); dy=(X.dec.values[i]-s.dec.values[j])*3600; e=X.eff.values[i]; r=np.hypot(dx,dy); q=(r>120)&(r<200)
for b in (10,4):
    for nm,u in (('N-S',dx),('O-W',dy)): k=q&(abs(u)<b); print(f'±{b}"',nm,'alle',k.sum(),'übrig (nicht ausgeblendet)',(k&e).sum(),'ausgeblendet',(k&~e).sum())
k=(r>60)&(abs(dx)<300)&(abs(dy)<300); print('Punkte im Kartenbild Nord',k.sum(),'davon übrig',(k&e).sum())

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="C G L P X b d dx dy e h i im j k m o p q r s t u w wert xyz z", back=0)

# ── cell 3 · succeeded ─────────────────────────────────────────────
import os,glob,numpy as np,pandas as pd,pyarrow.parquet as pq,astropy.units as U
from scipy.spatial import cKDTree; from astropy_healpix import HEALPix
try:
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.lines import Line2D; from matplotlib.patches import Patch
apply_figure_style(sizes=(12,11,10)); C=os.path.join(os.environ['CS_WORKDIR'],'.cache'); O=np.load(C+'/w9/abb.npz'); h=HEALPix(16384,order='nested'); L=300
xyz=lambda r,e:np.stack([np.cos(np.radians(e))*np.cos(np.radians(r)),np.cos(np.radians(e))*np.sin(np.radians(r)),np.sin(np.radians(e))],1)
def maske(v):
    z=[np.load(f'{C}/w9/{v}_WL_{i}.npz') for i in range(4)]; p=np.concatenate([q['pix'] for q in z]); w=np.concatenate([q['wt'] for q in z]); o=np.argsort(p,kind='stable'); return p[o],w[o]
def wert(M,ra,de):
    q=h.lonlat_to_healpix(ra*U.deg,de*U.deg); k=np.searchsorted(M[0],q); k[k==len(M[0])]=0; return np.where(M[0][k]==q,M[1][k],np.nan)
XN=pd.read_parquet(C+'/w9/nord.parquet',columns=['ra','dec','vis','rv','eff']); XN=XN[(XN.vis>.912)&(XN.rv>2)]
S=pd.concat([pq.read_table(f,columns=['ra','dec','vis','r']).to_pandas() for f in sorted(glob.glob(C+'/w9/p*_S.parquet'))]).drop_duplicates(['ra','dec']); XS=S[S.r/S.vis>2].copy(); MS=maske('smask'); XS['eff']=wert(MS,XS.ra.values,XS.dec.values)
print('Süd ohne Karteneintrag',XS.eff.isna().mean().round(3)); XS=XS[XS.eff.notna()]; XS['eff']=XS.eff>=.5
GN=pd.read_parquet(C+'/w9/gaia_alle.parquet').drop_duplicates(['ra','dec']); GS=pd.concat([pd.read_parquet(f) for f in glob.glob(C+'/w9/sgaia_*.parquet')]).drop_duplicates(['ra','dec']); P={}
for k,M,G,X in (('N',maske('mask'),GN,XN),('S',MS,GS,XS)):
    s=G[G.phot_g_mean_mag.between(8,9)].reset_index(drop=True); s=s[~np.isnan(wert(M,s.ra.values,s.dec.values))].reset_index(drop=True); s=s.sample(min(len(s),2000),random_state=0).reset_index(drop=True)
    l=cKDTree(xyz(X.ra.values,X.dec.values)).query_ball_point(xyz(s.ra.values,s.dec.values),2*np.sin(np.radians(430/3600)/2)); j=np.repeat(np.arange(len(s)),[len(q) for q in l]); i=np.concatenate([np.asarray(q,int) for q in l if q]); dx=((X.ra.values[i]-s.ra.values[j]+180)%360-180)*3600*np.cos(np.radians(s.dec.values[j])); dy=(X.dec.values[i]-s.dec.values[j])*3600; e=X.eff.values[i].astype(bool); r=np.hypot(dx,dy); q=(r>60)&(abs(dx)<L)&(abs(dy)<L); P[k]=(dx,dy,e,q); u=(r>120)&(r<200)
    print(k,'Sterne',len(s),'Punkte',q.sum(),'übrig',(q&e).sum(),'| 120-200" ±10": N-S alle/übrig',(u&(abs(dx)<10)).sum(),(u&e&(abs(dx)<10)).sum(),'O-W',(u&(abs(dy)<10)).sum(),(u&e&(abs(dy)<10)).sum())
T=[-300,-150,0,150,300]
def karte(a,k,grau):
    dx,dy,e,q=P[k]; im=a.imshow(100*O['f'+k],origin='lower',extent=[-L,L,-L,L],cmap='Blues',vmin=0,vmax=100)
    if grau: a.scatter(dx[q&~e],dy[q&~e],s=1.4,color='#111111',alpha=.35,lw=0,rasterized=True)
    a.scatter(dx[q&e],dy[q&e],s=2.4,color='#D55E00',lw=0,rasterized=True); a.set(xlim=(-L,L),ylim=(-L,L),xticks=T,yticks=T); set_frame(a,'boxed'); return im
fig,ax=plt.subplots(1,2,figsize=(9.6,5.4),layout='constrained',sharey=True)
for a,k,t in zip(ax,'NS',('Nordfeld: Nord-Süd-Streifen nicht abgedeckt','Südfeld: Streifen weitgehend abgedeckt')): im=karte(a,k,True); a.set_title(t); a.set_xlabel('West – Ost (Bogensekunden)')
ax[0].set_ylabel('Süd – Nord (Bogensekunden)'); fig.colorbar(im,ax=ax,shrink=.75,label='Von der Maske ausgeblendet (%)')
fig.legend(handles=[Line2D([],[],marker='o',ls='',color='#D55E00',ms=4,label='r-Wert verdorben (r/VIS über 2), bleibt übrig'),Line2D([],[],marker='o',ls='',color='#666666',ms=4,label='r-Wert verdorben, wird ausgeblendet')],loc='outside lower center',ncols=2)
# Shows: maske_nord_sued.png: Amtliche Maske um Sterne der Helligkeit 8 bis 9, Nord und Süd: Flächenkarten mit Punkten. Der Maskenstreifen liegt ost-westlich. Im Norden bleiben auf dem Nord-Süd-Arm verdorbene r-Werte übrig.
# Methods: maske_nord_sued.png
# 1. Maskengewicht um 1081 Sterne im Norden und 1646 im Süden (Gaia G 8 bis 9) übereinandergelegt, Raster 8 Bogensekunden.
# 2. Punkte: alle Galaxien heller als 24 mag mit r/VIS über 2 um dieselben Sterne, ab 60 Bogensekunden Abstand.
# 3. Übrig heißt im Norden: amtliche Marke EFF_COV nicht 0; im Süden: Kartengewicht am Ort der Galaxie mindestens 0,5.
# 4. Die Karte des Südens beruht auf der Hälfte der Maskendateien.
fig.savefig('dr1r/maske_nord_sued.png',dpi=250); check_figure(fig,'dr1r/maske_nord_sued.png',final_width_in=9.6,min_pt=8,pictures=False); plt.close(fig)
D=pd.read_parquet(C+'/w9/beispiel.parquet'); E=[-270,270,-270,270]
def bild(a,im):
    md=np.nanmedian(im); s=1.48*np.nanmedian(abs(im-md)); a.imshow(np.arcsinh((im-md)/s/3),origin='lower',cmap='gray_r',vmin=-.5,vmax=3.2,extent=E,interpolation='antialiased')
fig=plt.figure(figsize=(10,10.2),layout='constrained'); oben,unten=fig.subfigures(2,1,height_ratios=(1.05,1)); ax=oben.subplots(1,2,sharey=True)
for a,k,t in zip(ax,'NS',('a  North (CFIS r): 1081 stars, 8 < G < 9','b  South (DECam r): 1646 stars, 8 < G < 9')): im=karte(a,k,False); a.set_title(t); a.set_xlabel('East offset (arcsec)')
ax[0].set_ylabel('North offset (arcsec)'); oben.colorbar(im,ax=ax,shrink=.8,label='Masked by effective coverage, WL (%)')
oben.legend(handles=[Line2D([],[],marker='o',ls='',color='#D55E00',ms=4,label='unmasked galaxy (VIS < 24) with r/VIS flux ratio > 2')],loc='outside lower center')
bx=unten.subplots(1,3); bild(bx[0],O['v']); bild(bx[1],O['r']); bild(bx[2],O['r']); m=np.where(np.nan_to_num(O['mk'])<.5,1.,np.nan); bx[2].imshow(m,origin='lower',extent=E,cmap=matplotlib.colors.ListedColormap(['#3B78C2']),alpha=.45)
q=D[(D.rv>2)&D.eff]; bx[2].scatter(q.x,q.y,s=26,marker='o',facecolors='none',edgecolors='#D55E00',linewidths=1.3)
for a,t in zip(bx,('c  VIS','d  CFIS r','e  CFIS r with mask')): a.set_title(t); a.set(xlim=(-262,262),ylim=(-262,262),xticks=[],yticks=[]); set_frame(a,'boxed')
bx[0].plot([-240,-180],[-240,-240],color='k',lw=2.5); bx[0].text(-168,-240,"1 arcmin",va='center',bbox=dict(fc='white',ec='none',pad=1.5,alpha=.85)); bx[0].annotate('',xy=(-235,245),xytext=(-235,175),arrowprops=dict(arrowstyle='->',lw=1.6)); bx[0].text(-222,228,'N up, E left',va='center',bbox=dict(fc='white',ec='none',pad=1,alpha=.7))
unten.legend(handles=[Patch(fc='#3B78C2',alpha=.45,label='masked (weight < 0.5)'),Line2D([],[],marker='o',ls='',mfc='none',mec='#D55E00',mew=1.3,label='unmasked galaxy with r/VIS > 2')],loc='outside lower center',ncols=2)
# Shows: euclid_dr1_north_mask_v2.png: Amtliche Maske und übrig gebliebene verdorbene r-Werte um helle Sterne in Nord und Süd, darunter ein Beispielstern im Nordfeld. Im Norden bleiben sie auf dem Nord-Süd-Arm übrig.
# Methods: euclid_dr1_north_mask_v2.png
# 1. Oben: Maskengewicht (WL) um Gaia-Sterne G 8 bis 9; Punkte sind alle nicht ausgeblendeten Galaxien mit r/VIS über 2 ab 60 Bogensekunden Abstand.
# 2. Nicht ausgeblendet heißt im Norden: amtliche Marke EFF_COV nicht 0; im Süden: Kartengewicht mindestens 0,5.
# 3. Unten: Ausschnitte der DR1-Mosaiken um den Stern RA 205,342°, Dec +74,485°, einer der stärksten Fälle.
# 4. Blau unten: Maskengewicht unter 0,5 oder ohne Eintrag.
fig.savefig('meldung/euclid_dr1_north_mask_v2.png',dpi=200); check_figure(fig,'meldung/euclid_dr1_north_mask_v2.png',final_width_in=10,min_pt=8); plt.close(fig)

