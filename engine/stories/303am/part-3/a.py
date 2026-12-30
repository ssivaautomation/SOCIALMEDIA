import numpy as np,soundfile as sf,mido,subprocess
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,sosfiltfilt
from scipy.ndimage import uniform_filter1d
from tl import *
src=open('r.py').read();ns=dict(S=S,END=END,VO=VO,wt=wt);i=src.index("s_=lambda k");exec(src[i:src.index("NM={")],ns);globals().update({k:v for k,v in ns.items() if k[0]=='C' and k[1:].isdigit()});KN,KN0=ns['KN'],ns['KN0'];C={int(k[1:]):float(v) for k,v in ns.items() if k[0]=='C' and k[1:].isdigit()}
R=44100;N=int(R*(END+1.5));rg=np.random.default_rng(4)
import sys;sys.path.insert(0,'/home/claude/kit' if __import__('os').path.isdir('/home/claude/kit') else '.');from orch import play,shot
KH,KE,KD,F1,M1,M2=[ns[k] for k in('KH','KE','KD','F1','M1','M2')];C[0]=float(ns['C0']);mu=np.zeros((N,2),np.float32)
P=lambda k,n,t,d,v=.6,g=1.,**q:play(mu,k,n,float(t),float(d),v,g,**q)
M=lambda k,nn,t,d,v=.6,g=1.,**q:[P(k,n,t,d,v,g,pan=q.pop('pan',0) if i==0 else 0,**q) for i,n in enumerate(nn)]
X=lambda n,t,g=1.,**q:shot(mu,n,float(t),g,**q)
# HOOK
h=C[0];P('cbt',36,0,h,.9,1.5);P('tu',36,0,h,.8,1.);M('tb',(48,54),0,.9,.9,.8);M('vct',(48,49),0,h,.8,.9,cres=(.35,1.3));M('vnt',(73,74,80),.08,h-.1,.9,.8,cres=(.15,1.5));X('gongHit_f',0,.55,d=3.0);X('BDrumNewhit_v7_rr1',0,1.);X('susCymb1-cresc-Short',h-.02,.5,end=True)
for k,q in zip(KH,(.7,.7,1.)):X('BDrumNewhit_v7_rr2',k,q)
P('cb',38,C[1]-.1,C[4]-C[1],.5,1.2,att=.2);P('pno',26,C[1],4,.8,1.2);P('pno',50,C[2],3,.6,.8);P('pno',57,C[2]+.35,3,.5,.7);P('pno',25,C[3],4,1.,1.4);M('hn',(49,56),C[3],C[4]-C[3],.5,.6,cres=(1.,.4));X('gongHit_mf',C[3],.35,d=2.5)
M('vat',(62,63),C[4],C[5]-C[4],.5,.5,cres=(.2,1.5));X('susCymb1-cresc-Short',C[5]-.02,.4,end=True)
# the empty corridor: one high bowed note
P('solo',86,C[5]+.2,C[6]-C[5]-.2,.35,.42,att=.4);P('cb',38,C[5],C[6]-C[5],.4,1.,att=.2);X('susCymb1-bow-3',C[5]+.2,.28,d=3.)
x=C[6]+.05;k=0;pat=(38,38,39,38,38,41,39,38)
while x<C[7]-.2:
    f=(x-C[6])/(C[7]-C[6]);P('vcs',pat[k%8]+12,x,.35,.45+.4*f,.6+.5*f,pan=.15);(k%4==0) and P('cbs',38,x,.5,.6,.9);x+=.24;k+=1
# her tender words at the door: their theme, a half step low
for n,q in((64,.1),(68,.65),(71,1.2),(66,1.9)):P('pno',n-12,C[7]+q,2.4,.5,.8)
P('cbt',37,C[7],C[8]-C[7],.4,1.1,cres=(.4,1.3));M('vat',(61,62),C[7]+.6,C[8]-C[7]-.6,.4,.5,cres=(.1,1.2))
# the camera finds someone
P('cb',36,C[8],C[10]-C[8],.5,1.1);P('pno',24,F1,5,1.,1.5);X('gongHit_f',F1,.4,d=3.);M('vct',(49,50),F1,C[10]-F1,.6,.7,cres=(1.,.6));P('solo',85,F1+.2,C[10]-F1-.2,.35,.36,att=.3);P('solo',86,C[9],C[10]-C[9],.3,.32,att=.3)
# love: their theme, whole
th=[(65,0),(69,.5),(72,1.0),(70,1.5),(69,2.1),(65,2.6)]
for n,q in th:
    if C[10]+q<C[11]:P('pno',n,C[10]+.05+q,2.2,.45,.9)
for n,q,d in((77,.2,1.4),(74,1.6,1.6)):P('solo',n,C[10]+q,d,.4,.55,att=.12)
M('vc',(46,53),C[10],C[11]-C[10]+.1,.4,.6,att=.3);P('va',62,C[10],C[11]-C[10]+.1,.4,.55,att=.3)
# closer
P('cbt',36,C[11],C[12]-C[11],.6,1.2,cres=(.5,1.6))
for z,q,ns_ in((M1,.8,(50,51,56)),(M2,1.,(53,54,59))):M('vct',ns_,z,.8,.9,.8*q,rel=.2);P('pno',26,z,2,.9,1.2*q);X('BDrumNewhit_v7_rr2',z,.8*q)
M('vnt',(74,75,80),M1,C[12]-M1-.1,.6,.6,cres=(.1,1.7),rel=.05)
# nothing
P('solo',88,C[12]+.3,C[13]-C[12]-.5,.25,.25,att=.4)
# THE SCARE
z=C[13];d=C[14]-z;M('tb',(49,50,55),z,1.0,1.,1.);M('hn',(61,62,67),z,1.0,1.,.9);P('tu',32,z,1.4,1.,1.3);M('vnt',(82,83,88),z,d,1.,1.);M('vat',(75,76),z,d,1.,.9);M('vct',(61,62),z,d,1.,.9);P('pno',24,z,5,1.,1.8);P('pno',25,z,5,1.,1.6)
for n,g in(('BDrumNewhit_v7_rr1',1.2),('gongHit_fff',.9),('cymbal-crash1_ff',.7),('Anvil_Hit1_v3',.45),('alien1_ff',.45)):X(n,z,g,d=3.2)
# one year ago
P('cb',38,C[14],C[15]-C[14],.5,1.);P('vat',62,C[14]+.3,C[15]-C[14]-.35,.4,.45,cres=(.2,1.4))
z=C[15];P('pno',25,z,5,1.,1.6);P('pno',37,z,4,.8,.9);X('gongHit_f',z,.5,d=3.5);X('BDrumNewhit_v7_rr1',z,.9);M('tb',(49,50),z,1.6,.7,.7,cres=(1.,.3));P('cb',37,z,C[16]-z,.5,1.1);P('solo',84,z+.4,C[16]-z-.4,.35,.4,att=.3)
for n,q in((65,.1),(69,.65),(72,1.2),(73,1.9)):P('pno',n,C[16]+q,2.4,.45,.8)
P('vc',53,C[16]+.1,C[17]-C[16],.35,.6,att=.4);d=C[17]-C[16];M('vct',(50,51),C[16]+d*.5,d*.5-.04,.7,.7,cres=(.1,1.6),rel=.05);X('susCymb1-cresc-Short',C[17]-.02,.7,end=True)
z=C[17];P('tu',38,z,2.2,1.,1.4);M('tb',(50,45),z,1.8,.95,1.);P('cb',38,z,END-z,.8,1.4);P('pno',26,z,5,1.,1.7);X('gongHit_fff',z,.6,d=4.);X('BDrumNewhit_v7_rr2',z,1.2)
for n,q in th[:4]:P('pno',n+11,z+1.0+q*1.1,3,.4,.7)
M('vat',(62,63),z+.6,END-z-.8,.4,.5,cres=(.3,1.))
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
for a,b,k in((C[5],C[6],.25),(C[8],C[10],.25),(C[11],C[12],.2),(C[12],C[14],.06),(C[14],C[16],.35)):g[int(a*R):int(b*R)]=k
rn*=uniform_filter1d(g,int(.05*R));add(dry,0,rn,.050,-.1)
def knock():t=T(.35);return (np.sin(2*np.pi*(150*t+5*(1-np.exp(-t*60))))*np.exp(-t*26)+.55*bp(nz(.35),250,1500)*np.exp(-t*55)+.35*np.sin(2*np.pi*318*t)*np.exp(-t*34))

for K,q in((KH,1.7),(KN0,1.1),(KN,1.5),(KD,1.4),(KE,1.5)):
    for k in K:add(fx,k,knock(),q)
def bip(at,fs,k=.11):
    for j,f in enumerate(fs):t=T(.3);add(dry,at+j*.12,np.sin(2*np.pi*f*t)*np.exp(-t*16),k)
bip(C[4]+.15,(1318,1760));bip(F1,(988,988,1318),.13);bip(M1,(1318,1318),.12);bip(M2,(1760,1760,1760),.12);bip(C[12]+.1,(784,523),.10);bip(C[14]+.05,(1046,1318,1568),.10)
# camera hum and static
def stat(at,d,k):t=T(d);add(dry,at,bp(nz(d),900,7000)*np.exp(-t*4/d)*(.5+.5*(rg.random(len(t))>.5)),k)
for a,b in((C[5],C[6]),(C[8],C[10]),(C[11],C[13])):d=b-a;t=T(d);add(dry,a,bp(nz(d),300,2600)*env(d,.03,.03),.012);add(dry,a,np.sin(2*np.pi*120*t)*env(d,.05,.05),.012)
for q,k in((C[5],.10),(C[8],.07),(F1-.05,.06),(M1,.10),(M1+.30,.09),(M2,.12),(M2+.35,.10),(C[12],.10)):stat(q,.28,k)
def creak(d=.55):
    t=T(d);f=210+90*np.sin(2*np.pi*1.7*t)+60*t;p=np.cumsum(f)/R;return bp(np.sign(np.sin(2*np.pi*p))*(.4+.6*(rg.random(len(t))>.4)),350,2400)*np.sin(np.pi*t/d)**1.3
add(fx,C[7]+.3,creak(.7),.08)
x=C[8]+.2
while x<C[13]-.2:
    if not C[10]<x<C[11]:
        f=(x-C[8])/(C[13]-C[8]);t=T(.4);hh=np.sin(2*np.pi*(44*t+3*(1-np.exp(-t*25))))*np.exp(-t*14);add(dry,x,hh,.18+.38*f);add(dry,x+.22,hh,.12+.28*f)
    x+=1.1-.40*(x-C[8])/(C[13]-C[8])
for q,k in((0,1.1),(C[1],.35),(C[3],.6),(F1,.8),(M1,.6),(M2,.8),(C[13],1.25),(C[15],.9),(C[17],1.0)):add(fx,q,boom(),k)
add(fx,C[13]-.42,bp(nz(.42),200,5000)*(T(.42)/.42)**3,.4);add(fx,C[15]-.6,bp(nz(.6),200,4000)*(T(.6)/.6)**3,.3)
d=C[14]-C[13];t=T(d);add(fx,C[13],np.tanh(3*bp(nz(d),500,3200))*np.exp(-t*2.2),.30)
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
a_,b_=int(C[4]*R),int(C[12]*R);mu*=.072/rms(mu[a_:b_]);fx*=.050/rms(fx[a_:b_])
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
LB={'N':'','M':'DANIEL: ','P':'ANNA (PHONE): ','D':'ANNA (DOOR): ','B':'BOTH: '}
open('subs.srt','w').write('\n'.join(f"{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n{LB[WHO[c[0][3]]]}{' '.join(w[2] for w in c)}\n" for i,c in enumerate(CH)))
