# W01 sound: real orchestra (kit/orch.py), exciting; whooshes, booms and a sky chord
import numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,sosfiltfilt
from scipy.ndimage import uniform_filter1d
from tl import *
import re as _r;src=open('r.py').read();i=src.index("s_=lambda k");exec(src[i:src.index("HIT=")])
R=44100;N=int(R*(END+1.5));rg=np.random.default_rng(4)
import sys;sys.path.insert(0,'/home/claude/kit' if __import__('os').path.isdir('/home/claude/kit') else '.');from orch import play,shot
mu=np.zeros((N,2),np.float32)
P=lambda k,n,t,d,v=.6,g=1.,**q:play(mu,k,n,float(t),float(d),v,g,**q)
M=lambda k,nn,t,d,v=.6,g=1.,**q:[P(k,n,t,d,v,g,**q) for n in nn]
X=lambda n,t,g=1.,**q:shot(mu,n,float(t),g,**q)
B_=60/138/2   # eighth note
def hit(z,ns_=(50,57,62),g=1.):
    M('tb',ns_,z,.9,.95,.8*g);M('hn',[n+12 for n in ns_[:2]],z,.9,.9,.6*g);P('tu',ns_[0]-12,z,1.0,.95,1.1*g);X('BDrumNewhit_v7_rr1',z,1.1*g);X('cymbal-crash1_ff',z,.30*g,d=2.5);P('pno',ns_[0]-24,z,3,1.,1.2*g)
def drive(a,b,root,pat=(0,0,7,0,8,7,3,7),g0=.6,g1=1.,hi=0):
    x=a;k=0
    while x<b-.05:
        f=(x-a)/(b-a);g=g0+(g1-g0)*f;ac=1.35 if k%4==0 else 1.
        P('vcs',root+12+pat[k%8],x,.25,.6+.3*f,.8*g*ac,pan=.15)
        if hi:P('vcs',root+24+pat[(k+4)%8],x,.2,.7,.5*g*ac,pan=-.2)
        if k%4==0:P('cbs',root,x,.4,.8,1.1*g);X('BDrumNewhit_v7_rr2',x,.42*g)
        x+=B_;k+=1
# hook: hit on frame one, then the run starts
hit(0,(50,57,62),1.2);X('gongHit_f',0,.4,d=2.5);M('vnt',(74,77),.05,C1,.8,.6,cres=(.3,1.2));drive(.45,C2,38,g0=.7,g1=.9)
X('susCymb1-cresc-Short',C2-.02,.55,end=True);hit(C2,(46,53,58));drive(C2+B_*2,C4,34,(0,7,12,7,0,7,10,7),.5,.7)
M('vc',(50,53),C3,C4-C3,.5,.5,att=.2);X('susCymb1-cresc-Short',C4-.02,.6,end=True)
hit(C4,(50,57,65));drive(C4,C6,38,g0=.8,g1=1.);M('hn',(62,65),C5,C6-C5,.7,.6,cres=(.5,1.2));X('susCymb1-cresc-Short',C6-.02,.6,end=True)
hit(C6,(51,58,63),1.05);drive(C6,C8,39,g0=.9,g1=1.1,hi=1);M('vnt',(75,79,82),C7,C8-C7,.8,.6,cres=(.3,1.3));X('susCymb1-cresc-Short',C8-.02,.7,end=True)
hit(C8,(53,60,65),1.1);drive(C8,C9,41,g0=1.,g1=1.1,hi=1);hit(C9,(46,53,62),.9)
# the centre: weightless
z=C9;d=C10-z;M('vn',(74,77,81),z+.1,d,.5,.6,att=.4);M('va',(62,65),z+.1,d,.5,.6,att=.4)
for k,n in enumerate((74,77,81,86,81,77,74,77)):
    if z+.3+k*.3<C10:P('pno',n,z+.3+k*.3,1.6,.5,.7)
hit(C10,(50,57,62));drive(C10,C11,38,g0=1.,g1=1.2,hi=1);X('susCymb1-cresc-Short',C12-.02,.8,end=True)
drive(C11,C12,43,(0,7,12,7,0,7,12,14),.9,1.2,hi=1);M('vnt',(74,79,83),C11,C12-C11,.8,.6,cres=(.3,1.3))
# sky: big major chord
hit(C12,(55,62,67),1.15);M('hn',(67,71,74),C12,C14-C12,.8,.7);M('vn',(79,83,86),C12,C14-C12,.7,.7);M('vc',(43,50),C12,C14-C12,.7,.7)
# he hangs: one high note. then the drop
P('solo',86,C14,C15-C14,.4,.5,att=.1);X('susCymb1-cresc-Short',C15-.02,.5,end=True)
hit(C15,(49,55,61),1.15);X('gongHit_f',C15,.4,d=3.);M('vct',(49,55),C15,C16-C15,.8,.7,cres=(.6,1.3))
for k in range(3):hit(wt('again','t2')+k*(C17-C16-.3)/3 if k==0 else C16+.1+k*(C17-C16-.2)/3,((50,57,62),(51,58,63),(53,60,65))[k],.7)
drive(C16,C17,38,g0=.9,g1=1.2,hi=1);X('susCymb1-cresc-Short',C17-.02,.5,end=True)
hit(C17,(46,53,58),.9);drive(C17+B_*2,C18,34,(0,7,12,7,0,7,10,7),.6,1.);hit(C18,(50,57,62),1.15);M('vn',(74,77,81),C18,END-C18-.3,.7,.6);drive(C18+B_*2,END-.5,38,g0=.7,g1=.9)
mu=mu.astype(np.float64)
T=lambda d:np.arange(int(d*R))/R
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=R,output='sos'),x);lpf=lambda x,a,o=2:sosfilt(butter(o,a,'low',fs=R,output='sos'),x);hpf=lambda x,a:sosfilt(butter(2,a,'high',fs=R,output='sos'),x);nz=lambda d:rg.normal(size=int(d*R))
def mkir(d,k,c):
    i=rg.normal(size=(int(d*R),2))*np.exp(-T(d)*k)[:,None];i=np.stack([lpf(i[:,q],c) for q in(0,1)],1);return i/np.sqrt((i**2).sum(0))
room=mkir(.7,9,4200);hallr=mkir(2.6,2.4,3800)
cv=lambda x,ir,k:x+k*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
mu=cv(mu,mkir(2.2,2.6,5200),.30);fx=np.zeros((N,2));dry=np.zeros((N,2))
def add(b,t,s,k=1,pan=0):
    i=int(float(t)*R)
    if i<0:s=s[-i:];i=0
    s=s[:max(0,N-i)];b[i:i+len(s),0]+=s*k*(1-max(0,pan));b[i:i+len(s),1]+=s*k*(1+min(0,pan))
env=lambda d,a,r:np.minimum(1,T(d)/a)*np.minimum(1,(d-T(d))/r)
def boom(d=3,f=27,b=80):t=T(d);return np.tanh(1.6*np.sin(2*np.pi*(f*t+(b-f)/9*(1-np.exp(-t*9))))*np.exp(-t*1.7))+.3*lpf(nz(d),400)*np.exp(-t*4)

def whoosh(at,d,k,up=1):
    t=T(d);x=t/d;add(fx,at-(d if up else 0),(bp(nz(d),250,1800)+.5*bp(nz(d),1800,7000))*(x**2.5 if up else (1-x)**2.5),k)
for q,k in((0,1.),(C2,.9),(C4,.9),(C6,1.),(C8,.9),(C10,.8),(C12,.9),(C15,1.2),(C17,.6),(C18,.9)):add(fx,q,boom(),k)
for q in(C1,C2,C4,C5,C6,C7,C8,C10,C12,C15,C17):whoosh(q,.38,.45)
whoosh(C2,1.0,.6,0);whoosh(C15,1.1,.7,0)
# falling rumble (what his ears would make up), hotter = deeper
def rum(a,b,lo,hi,k):d=b-a;add(dry,a,bp(nz(d),lo,hi)*env(d,.12,.12)*(.8+.2*np.sin(2*np.pi*5*T(d))),k)
rum(.1,C1,120,900,.25);rum(C4,C6,150,1400,.28);rum(C6,C8,50,420,.5);rum(C8,C9,60,900,.4);rum(C11,C12,200,1800,.28)
for q in np.random.default_rng(3).uniform(C6,C9,26):add(dry,q,bp(nz(.09),900,5000)*np.exp(-T(.09)*50),.35,rg.uniform(-.6,.6))
for q in(wt('air','p1'),wt('burn','p1')):t=T(.3);add(dry,q,np.sin(2*np.pi*1175*t)*np.exp(-t*18),.13)
for k in range(5):  # the dot passing the centre
    q=C16+.3+k*.36
    if q<C17:whoosh(q,.22,.3)
fx=cv(fx,hallr,.16)+dry
# ---- voices
v=np.zeros((N,2));rms=lambda x:np.sqrt((x**2).mean())
def load(i):a,sr=sf.read(i+'.wav');return a/np.sqrt((a[abs(a)>.02]**2).mean())
def lev(a):e=np.sqrt(uniform_filter1d(a**2,int(.012*R))+1e-9);return a*uniform_filter1d(np.where(e>.9,(.9/e)**.55,1),int(.02*R))
def dees(a):h=bp(a,5200,9500);e=np.sqrt(uniform_filter1d(h**2,int(.006*R))+1e-9);return a-h*np.clip(1-(.16/np.maximum(e,.16)),0,.75)
def nar(a):return lev(a)
def breath(a,k):e=np.sqrt(uniform_filter1d(a**2,int(.02*R))+1e-9);return a+k*bp(rg.normal(size=len(a)),1800,7500)*e
for i,who,_,_,_ in V:
    x=nar(load(i));q=np.zeros((N,2));add(q,S[i][0],x,.125);v+=cv(q,room,.07)
mu*=.070/rms(mu[:int(END*R)]);fx*=.045/rms(fx[:int(END*R)])
act=uniform_filter1d(np.clip(uniform_filter1d(abs(v).max(1),int(.10*R))*28,0,1),int(.2*R));mu*=(1-.50*act)[:,None];fx*=(1-.42*act)[:,None]
n=int(END*R)
for _ in range(3):
    bed=mu+fx;eg=np.zeros(N)
    for i,(a,b) in S.items():
        x,y=int(a*R),int(b*R);r=20*np.log10(rms(v[x:y])/rms(bed[x:y]));need=9.5
        if r<need:eg[max(0,x-int(.06*R)) :y+int(.05*R)]=r-need
        print(i,round(r,1),end=' ')
    print();g=10**(uniform_filter1d(eg,int(.16*R))/20);mu*=g[:,None];fx*=g[:,None]
fo=np.ones(n);fo[-int(.25*R):]=np.linspace(1,0,int(.25*R))
for nm,b in(('narration',v),('music',mu),('effects',fx)):sf.write(f'stem_{nm}.wav',b[:n]*fo[:,None]*.9,R)
sf.write('mix.wav',np.tanh((v+mu+fx)[:n]*1.1)*fo[:,None],R)
ts=lambda t:f"{int(t//3600):02}:{int(t//60)%60:02}:{int(t%60):02},{int(t%1*1000):03}"
LB={'N':'','M':'DANIEL: ','P':'ANNA (PHONE): ','D':'ANNA (DOOR): ','B':'BOTH: '}
open('subs.srt','w').write('\n'.join(f"{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n{''}{' '.join(w[2] for w in c)}\n" for i,c in enumerate(CH)))
