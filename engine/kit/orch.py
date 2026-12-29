"""Real recorded orchestra: VSCO 2 Community Edition (CC0). play() reads the nearest recorded note and layer."""
import soundfile as sf,numpy as np,glob,re,os,functools
from scipy.signal import resample_poly
B=os.environ.get('VSCO','/home/claude/kit/VSCO-2-CE')+'/';R=44100
D=dict(vc='Strings/Cello Section/susvib',vct='Strings/Cello Section/trem',vcs='Strings/Cello Section/spic',cb='Strings/Solo Contrabass/SusVib',cbt='Strings/Solo Contrabass/Trem',cbs='Strings/Solo Contrabass/Spic',va='Strings/Viola Section/susvib',vat='Strings/Viola Section/trem',vn='Strings/Violin Section/susVib',vnt='Strings/Violin Section/Trem',solo='Strings/Solo Violin/Arco Vib',tb='Brass/OldTrombone/Sustain',hn='Brass/F Horn/sus',tu='Brass/Tuba/sus',pno='Keys/Upright Nr1')
PC=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11);LY=dict(pp=.2,p=.3,mp=.4,mf=.55,f=.8,ff=.9,fff=1.)
@functools.lru_cache(600)
def rd(f):
    a,sr=sf.read(f,always_2d=True);a=a[:,:2] if a.shape[1]>1 else np.repeat(a,2,1)
    return (resample_poly(a,R,sr,axis=0) if sr!=R else a).astype(np.float32)
def f0(a,guess):
    x=a[int(.6*R):int(1.4*R)].mean(1) if len(a)>1.5*R else a[int(.05*R):].mean(1)
    if len(x)<4000:return None
    n=1<<18;S=abs(np.fft.rfft(x*np.hanning(len(x)),n));fr=np.fft.rfftfreq(n,1/R);best=[]
    for o in(-24,-12,0,12,24):
        g=guess*2**(o/12);s=0
        for h in range(1,7):
            m=(fr>g*h*.97)&(fr<g*h*1.03);s+=np.log(S[m].max()+1e-6) if m.any() else -5
        # odd harmonics must exist
        best.append((s,o))
    return max(best)[1]
@functools.lru_cache(40)
def inst(k):
    L=[]
    for f in sorted(glob.glob(B+D[k]+'/*.wav')):
        b=os.path.basename(f);m=re.search(r'_([A-G]#?)(\d)[_.]',b)
        if not m:continue
        q=re.search(r'_v(\d)',b);l=re.search(r'_(pp|p|mp|mf|f|ff|fff)[_.]',b);L.append([12*(int(m[2])+1)+PC[m[1][0]]+('#' in m[1]),int(q[1]) if q else LY[l[1]] if l else 1,f])
    # some folders name octaves one lower: calibrate by listening to pitch
    os_=[f0(rd(f),440*2**((n-69)/12)) for n,_,f in L[::max(1,len(L)//9)]];os_=[o for o in os_ if o is not None];off=int(np.median(os_)) if os_ else 0;off=12*round(off/12)
    mx=max(l for _,l,_ in L);return [(n+off,l/mx,f) for n,l,f in L],off
def play(buf,k,note,t,d,v=.7,g=1.,pan=0,att=.0,rel=.35,cres=None):
    L,_=inst(k);n0=min(abs(n-note) for n,_,_ in L);C=[x for x in L if abs(x[0]-note)==n0];n,l,f=min(C,key=lambda x:abs(x[1]-v));a=rd(f);r=2**((note-n)/12)
    if abs(r-1)>1e-4:
        i=np.arange(0,len(a)-2,r);j=i.astype(int);w=(i-j)[:,None];a=a[j]*(1-w)+a[j+1]*w
    m=int((d+rel)*R)
    while len(a)<m and len(a)>1.5*R:  # long notes: overlap the middle of the bow stroke
        x=int(.35*R);s=int(.8*R);e=int(len(a)-.7*R)
        if e-s<2*x:break
        body=a[s:e].copy();w=np.linspace(0,1,x)[:,None];a=np.concatenate([a[:e-x],a[e-x:e]*np.sqrt(1-w)+body[:x]*np.sqrt(w),body[x:]])
        a=a if len(a)>e+x else a
    a=a[:m].copy();q=min(int(rel*R),len(a));a[-q:]*=np.linspace(1,0,q)[:,None]**1.5
    if att:q=min(int(att*R),len(a));a[:q]*=np.linspace(0,1,q)[:,None]
    if cres:a*=(cres[0]+(cres[1]-cres[0])*np.linspace(0,1,len(a))**1.6)[:,None]
    a=a*(g*(.35+.65*v));a[:,0]*=1-max(0,pan);a[:,1]*=1+min(0,pan);i=int(t*R)
    if i<0:a=a[-i:];i=0
    a=a[:max(0,len(buf)-i)];buf[i:i+len(a)]+=a
def shot(buf,name,t,g=1.,d=None,pan=0,rate=1.,rev=False,end=False,fade=.3):
    """one-shot percussion; end=True makes its loudest point land on t; rev plays backwards"""
    f=glob.glob(B+'Percussion/**/'+name+'*.wav',recursive=True)[0];a=rd(f)
    if rate!=1:i=np.arange(0,len(a)-2,rate);j=i.astype(int);a=a[j]
    if rev:a=a[:min(len(a),int((d or 4)*R))][::-1]
    if end:e=np.sqrt(np.convolve((a**2).sum(1),np.ones(800)/800,'same'));p=int(np.argmax(e));t-=p/R
    elif d:a=a[:int(d*R)]
    a=a.copy();q=min(int(fade*R),len(a));a[-q:]*=np.linspace(1,0,q)[:,None];a=a/(abs(a).max()+1e-9)*g;a[:,0]*=1-max(0,pan);a[:,1]*=1+min(0,pan);i=int(t*R)
    if i<0:a=a[-i:];i=0
    a=a[:max(0,len(buf)-i)];buf[i:i+len(a)]+=a
if __name__=='__main__':
    for k in D:L,o=inst(k);print(k,len(L),'octave shift',o,'range',min(L)[0],max(L)[0])
