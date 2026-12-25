
import sys,os,traceback; C=sys.argv[1]; part=int(sys.argv[2]); exec(open(C+'/w9/scan9.py').read())
from astropy_healpix import HEALPix
W=json.load(open(C+'/hats.json'))['phz_photo_z_wide']; W=[W[i] for i in np.random.default_rng(9).permutation(len(W))][part::4]
def dec(k):
    m=re.search(r'Norder=(\d+)/.*Npix=(\d+)',k); return HEALPix(2**int(m[1]),order='nested').healpix_to_lonlat(int(m[2]))[1].deg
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
