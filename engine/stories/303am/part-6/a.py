import numpy as np,soundfile as sf,mido,subprocess
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,sosfiltfilt
from scipy.ndimage import uniform_filter1d
from tl import *
src=open('r.py').read();ns=dict(S=S,END=END,VO=VO,wt=wt);i=src.index("s_=lambda k");exec(src[i:src.index("NM={")],ns);globals().update({k:v for k,v in ns.items() if k[0]=='C' and k[1:].isdigit()});KN=ns['KN'];_d=ns['_d'];C={int(k[1:]):float(v) for k,v in ns.items() if k[0]=='C' and k[1:].isdigit()}
R=44100;N=int(R*(END+1.5));rg=np.random.default_rng(4)
import sys;sys.path.insert(0,'/home/claude/kit' if __import__('os').path.isdir('/home/claude/kit') else '.');from orch import play,shot
KE,KD,NM_=[ns[k] for k in('KE','KD','NM_')];C[0]=float(ns['C0']);mu=np.zeros((N,2),np.float32)
P=lambda k,n,t,d,v=.6,g=1.,**q:play(mu,k,n,float(t),float(d),v,g,**q)
M=lambda k,nn,t,d,v=.6,g=1.,**q:[P(k,n,t,d,v,g,pan=q.pop('pan',0) if i==0 else 0,**q) for i,n in enumerate(nn)]
X=lambda n,t,g=1.,**q:shot(mu,n,float(t),g,**q)
# HOOK
h=C[1];P('cbt',36,0,h,.9,1.5);P('tu',36,0,h,.8,1.);M('tb',(48,54),0,.9,.9,.8);M('vct',(48,49),0,h,.8,.9,cres=(.35,1.3));M('vnt',(73,74,80),.08,h-.1,.9,.8,cres=(.15,1.5));X('gongHit_f',0,.55,d=3.0);X('BDrumNewhit_v7_rr1',0,1.);X('susCymb1-cresc-Short',h-.02,.5,end=True)
# bedroom and front door
D1=float(ns['D1']);P('cb',38,C[1],C[3]-C[1],.5,1.1,att=.2);P('pno',50,C[1],3,.6,.8);P('pno',57,C[1]+.5,3,.5,.7);P('pno',61,C[1]+1.,3,.45,.7);P('solo',81,C[1]+.4,C[2]-C[1]-.4,.35,.42,att=.3)
P('pno',26,C[2],4,1.,1.4);X('gongHit_mf',C[2],.4,d=2.5);M('vat',(62,63),C[2],C[3]-C[2],.45,.5,cres=(.2,1.3))
# blue Anna: soft; red Anna: wrong
for n,q in((65,0),(69,.4),(72,.8)):P('pno',n,C[3]+.05+q,2.,.45,.8)
M('vc',(46,53),C[3],D1-C[3]+.1,.4,.6,att=.3);P('pno',25,D1,4,1.,1.5);X('BDrumNewhit_v7_rr1',D1,.8);M('vct',(49,50),D1,C[4]-D1,.55,.7,cres=(1.1,.4));P('solo',86,D1,C[4]-D1,.35,.42,att=.3)
# love: their theme, over the picture of the two of them
th=[(65,0),(69,.4),(72,.8),(70,1.2),(69,1.7),(65,2.1)]
for n,q in th:P('pno',n,C[4]+.05+q,2.2,.45,.9)
for n,q,d in((77,.2,1.2),(74,1.4,1.1)):P('solo',n,C[4]+q,d,.4,.55,att=.12)
M('vc',(46,53),C[4],C[5]-C[4]+.1,.4,.6,att=.3);P('va',62,C[4],C[5]-C[4]+.1,.4,.55,att=.3)
# the handle turns
P('cbt',36,C[5],C[6]-C[5],.6,1.2,cres=(.4,1.6));M('vat',(61,62),C[5],C[6]-C[5],.5,.6,cres=(.1,1.5));x=C[5]+.5;k=0
while x<C[6]-.1:P('vcs',(50,50,51,50)[k%4],x,.35,.5+.08*k,.7+.1*k,pan=.15);x+=.24;k+=1
# the lights go out
z=C[6];P('pno',25,z,5,1.,1.7);P('pno',26,z,4,1.,1.2);X('gongHit_f',z,.6,d=3.);X('BDrumNewhit_v7_rr2',z,1.1);M('tb',(49,50),z,1.1,.8,.8,cres=(1.,.2));P('cb',37,z,C[7]-z,.5,1.)
P('solo',88,S['c2'][1]+.1,C[8]-S['c2'][1]-.1,.28,.40,att=.4)
# two voices in the dark: the theme a half step low, two pianos
for n,q in((64,.1),(68,.5),(71,.9)):P('pno',n-12,C[8]+q,2.4,.5,.8,pan=-.5);P('pno',n-11,C[8]+q+.12,2.4,.4,.7,pan=.5)
P('cbt',37,C[8],C[11]-C[8],.4,1.1,cres=(.4,1.5));x=C[10];k=0
while x<C[11]-.1:f=(x-C[10])/(C[11]-C[10]);P('vcs',(50,50,51,50)[k%4],x,.35,.45+.4*f,.6+.5*f,pan=.3*(-1)**k);x+=.26;k+=1
P('solo',89,C[11],C[12]-C[11]-.25,.26,.36,att=.4)
# THE SCARE
z=C[12];d=C[13]-z;M('tb',(49,50,55),z,1.0,1.,1.);M('hn',(61,62,67),z,1.0,1.,.9);P('tu',32,z,1.4,1.,1.3);M('vnt',(82,83,88),z,d,1.,1.);M('vat',(75,76),z,d,1.,.9);M('vct',(61,62),z,d,1.,.9);P('pno',24,z,5,1.,1.8);P('pno',25,z,5,1.,1.6)
for n,g in(('BDrumNewhit_v7_rr1',1.2),('gongHit_fff',.9),('cymbal-crash1_ff',.7),('Anvil_Hit1_v3',.6),('alien1_ff',.45)):X(n,z,g,d=3.2)
P('cb',38,C[13],C[14]-C[13],.5,1.);P('vat',62,C[13]+.2,C[14]-C[13]-.2,.4,.45,cres=(.2,1.4))
for z in(C[14],float(ns['D2'])):P('pno',25,z,3,1.,1.2);X('BDrumNewhit_v7_rr1',z,.7)
z=C[15];P('tu',38,z,2.2,1.,1.4);M('tb',(50,45),z,1.8,.95,1.);P('cb',38,z,END-z,.8,1.4);P('pno',26,z,5,1.,1.7);X('gongHit_fff',z,.6,d=4.);X('BDrumNewhit_v7_rr2',z,1.2)
for n,q in th[:3]:P('pno',n+11,z+.4+q*.9,3,.4,.7)
M('vat',(62,63),z+.4,END-z-.6,.4,.5,cres=(.3,1.))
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
rn=bp(nz(END+1),900,7500)*.5+bp(nz(END+1),200,900)*.35;g=np.ones(len(rn))
for a,b,k in((C[4],C[5],.5),(C[6],C[8],.5),(C[11],C[12],.05)):g[int(a*R):int(b*R)]=k
rn*=uniform_filter1d(g,int(.05*R));add(dry,0,rn,.050,-.1)
def knock():t=T(.35);return (np.sin(2*np.pi*(150*t+5*(1-np.exp(-t*60))))*np.exp(-t*26)+.55*bp(nz(.35),250,1500)*np.exp(-t*55)+.35*np.sin(2*np.pi*318*t)*np.exp(-t*34))

for K,q in((KN,1.2),(KD,1.5),(KE,1.5)):
    for k in K:add(fx,k,knock(),q)
def bip(at,fs,k=.11):
    for j,f in enumerate(fs):t=T(.3);add(dry,at+j*.12,np.sin(2*np.pi*f*t)*np.exp(-t*16),k)

def click(k):return (bp(nz(.05),1500,9000)*np.exp(-T(.05)*130))*k
add(dry,C[6],click(1.),.7);t=T(1.1);p=np.cumsum(120*np.exp(-t*2.2)+18)/R;add(fx,C[6]+.05,np.sin(2*np.pi*p)*(1-t/1.1)+.3*np.sin(4*np.pi*p)*np.exp(-t*4),.35)
t=T(1.3);clang=sum(np.sin(2*np.pi*f*t)*np.exp(-t*q)*k for f,q,k in((740,6,.5),(1187,8,.45),(1903,10,.35),(2960,14,.25)))+bp(nz(1.3),900,7000)*np.exp(-t*45)*.8;add(fx,C[12],clang,.7);add(fx,C[13]-.1,clang,.12)
def creak(d=.55):
    t=T(d);f=210+90*np.sin(2*np.pi*1.7*t)+60*t;p=np.cumsum(f)/R;return bp(np.sign(np.sin(2*np.pi*p))*(.4+.6*(rg.random(len(t))>.4)),350,2400)*np.sin(np.pi*t/d)**1.3
add(fx,C[5]+.5,creak(1.),.16);add(dry,C[5]+1.45,click(1.),.8);add(fx,C[7]+.05,creak(1.2),.13)
x=C[7]+.1
while x<C[12]-.2:
    if 1:
        f=(x-C[7])/(C[12]-C[7]);t=T(.4);hh=np.sin(2*np.pi*(44*t+3*(1-np.exp(-t*25))))*np.exp(-t*14);add(dry,x,hh,.18+.38*f);add(dry,x+.22,hh,.12+.28*f)
    x+=.9-.40*(x-C[7])/(C[12]-C[7])
for q,k in((0,1.1),(C[2],.6),(D1,.6),(C[6],1.1),(C[8],.5),(C[12],1.25),(C[14],.6),(C[15],1.0)):add(fx,q,boom(),k)
add(fx,C[12]-.42,bp(nz(.42),200,5000)*(T(.42)/.42)**3,.4)
d=C[13]-C[12];t=T(d);add(fx,C[12],np.tanh(3*bp(nz(d),500,3200))*np.exp(-t*2.2),.30)
fx=cv(fx,hallr,.22)+dry
# ---- voices
v=np.zeros((N,2));rms=lambda x:np.sqrt((x**2).mean())
def load(i):a,sr=sf.read(i+'.wav');return a/np.sqrt((a[abs(a)>.02]**2).mean())
def lev(a):e=np.sqrt(uniform_filter1d(a**2,int(.012*R))+1e-9);return a*uniform_filter1d(np.where(e>.9,(.9/e)**.55,1),int(.02*R))
def dees(a):h=bp(a,5200,9500);e=np.sqrt(uniform_filter1d(h**2,int(.006*R))+1e-9);return a-h*np.clip(1-(.16/np.maximum(e,.16)),0,.75)
def nar(a):return lev(a)
def breath(a,k):e=np.sqrt(uniform_filter1d(a**2,int(.02*R))+1e-9);return a+k*bp(rg.normal(size=len(a)),1800,7500)*e
def ph(a):b=bp(breath(a,.12),330,3600,3);b=np.tanh(b*1.8)/1.3;return lev(b*1.45)+bp(rg.normal(size=len(a)),500,3200)*.025
def dr(a):a=np.pad(a,(0,int(.5*R)));b=lpf(a,1150,2)*1.15+.10*bp(a,1500,3600);return lev(b*1.25)
wet={'N':(room,.09),'M':(room,.16),'P':(room,.10),'D':(hallr,.42)}
for i,who,_,_,_ in V:
    a=load(i);j=S[i][0]
    for w in({'B':'PD'}.get(who,who)):
        x={'N':nar,'M':nar,'P':ph,'D':dr}[w](a)
        if i=='s1':y=resample_poly(a,13,10);x=np.zeros(max(len(a),len(y)));x[:len(a)]+=a;x[:len(y)]+=.8*y;x=lev(np.tanh(x*1.5))*1.7
        q=np.zeros((N,2));add(q,j+(.045 if who=='B' and w=='D' else 0),x,.115*{'N':1.08,'M':1.0,'P':1.0,'D':1.08}[w]*(.78 if who=='B' else 1),{'N':0,'M':.06,'P':(-.12 if who!='B' else -.5),'D':(.10 if who!='B' else .5)}[w]);v+=cv(q,*wet[w])
a_,b_=int(C[1]*R),int(C[8]*R);mu*=.072/rms(mu[a_:b_]);fx*=.050/rms(fx[a_:b_])
act=uniform_filter1d(np.clip(uniform_filter1d(abs(v).max(1),int(.10*R))*28,0,1),int(.2*R));mu*=(1-.50*act)[:,None];fx*=(1-.42*act)[:,None]
n=int(END*R)
for _ in range(3):
    bed=mu+fx;eg=np.zeros(N)
    for i,(a,b) in S.items():
        x,y=int(a*R),int(b*R);r=20*np.log10(rms(v[x:y])/rms(bed[x:y]));need=9 if i!='s1' else 5.5
        if r<need:eg[max(0,x-int(.06*R)) if i!='s1' else x:y+int(.05*R)]=r-need
        print(i,round(r,1),end=' ')
    print();g=10**(uniform_filter1d(eg,int(.16*R))/20);mu*=g[:,None];fx*=g[:,None]
fo=np.ones(n);fo[-int(.25*R):]=np.linspace(1,0,int(.25*R))
for nm,b in(('narration',v),('music',mu),('effects',fx)):sf.write(f'stem_{nm}.wav',b[:n]*fo[:,None]*.9,R)
sf.write('mix.wav',np.tanh((v+mu+fx)[:n]*1.1)*fo[:,None],R)
ts=lambda t:f"{int(t//3600):02}:{int(t//60)%60:02}:{int(t%60):02},{int(t%1*1000):03}"
LB={'N':'','M':'DANIEL: ','P':'ANNA (PHONE): ','D':'ANNA (DOOR): ','B':'BOTH ANNAS: '}
open('subs.srt','w').write('\n'.join(f"{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n{LB[WHO[c[0][3]]]}{' '.join(w[2] for w in c)}\n" for i,c in enumerate(CH)))
