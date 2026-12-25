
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
