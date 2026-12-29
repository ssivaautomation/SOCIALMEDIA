import numpy as np,soundfile as sf,mido,subprocess
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,sosfiltfilt
from scipy.ndimage import uniform_filter1d
from tl import *
src=open('r.py').read();ns=dict(S=S,END=END,VO=VO,wt=wt);i=src.index("s_=lambda k");exec(src[i:src.index("NM={")],ns);globals().update({k:v for k,v in ns.items() if k[0]=='C' and k[1:].isdigit()});KN,KN0=ns['KN'],ns['KN0'];C={int(k[1:]):float(v) for k,v in ns.items() if k[0]=='C' and k[1:].isdigit()}
R=44100;N=int(R*(END+1.5));rg=np.random.default_rng(4)
import sys;sys.path.insert(0,'/home/claude/kit' if __import__('os').path.isdir('/home/claude/kit') else '.');from orch import play,shot
KH,KE,B1,B2=ns['KH'],ns['KE'],ns['B1'],ns['B2'];C[0]=float(ns['C0']);mu=np.zeros((N,2),np.float32)
P=lambda k,n,t,d,v=.6,g=1.,**q:play(mu,k,n,float(t),float(d),v,g,**q)
M=lambda k,nn,t,d,v=.6,g=1.,**q:[P(k,n,t,d,v,g,pan=q.pop('pan',0) if i==0 else 0,**q) for i,n in enumerate(nn)]
X=lambda n,t,g=1.,**q:shot(mu,n,float(t),g,**q)
# HOOK: hits on frame one, screams up to the knocks, stops dead
h=C[0];P('cbt',36,0,h,.9,1.5);P('tu',36,0,h,.8,1.);M('tb',(48,54),0,.9,.9,.8);M('vct',(48,49),0,h,.8,.9,cres=(.35,1.3));M('vnt',(72,73,79),.08,h-.1,.9,.8,cres=(.15,1.5));X('gongHit_f',0,.55,d=3.0);X('BDrumNewhit_v7_rr1',0,1.);X('susCymb1-cresc-Short',h-.02,.5,end=True)
for k,q in zip(KH,(.7,.7,1.)):X('BDrumNewhit_v7_rr2',k,q)
P('cb',38,C[1]-.1,C[3]-C[1],.5,1.2,att=.2);P('pno',26,C[1],4,.8,1.2);M('vat',(62,63),C[2],C[3]-C[2],.5,.5,cres=(.2,1.4))
P('pno',25,C[3],4,1.,1.4);X('gongHit_mf',C[3],.4,d=2.5);M('hn',(49,56),C[3],C[4]-C[3],.5,.6,cres=(1.,.4));P('solo',86,C[3]+.3,C[4]-C[3]-.4,.3,.3,att=.3)
P('vc',38,C[4],C[5]-C[4],.35,.8,att=.3)
# love: their theme, then it breaks off
th=[(65,0),(69,.5),(72,1.0),(70,1.5),(69,2.1),(65,2.6)]
for n,q in th:
    if C[5]+q<C[6]+.3:P('pno',n,C[5]+.05+q,2.4,.45,.85)
for n,q,d in((77,.1,1.3),(74,1.4,1.4)):P('solo',n,C[5]+q,d,.4,.55,att=.12)
M('vc',(46,53),C[5],C[6]-C[5]+.2,.4,.6,att=.3);P('va',62,C[5],C[6]-C[5]+.2,.4,.55,att=.3)
P('cb',33,C[6],C[7]-C[6],.4,1.1,att=.2);P('solo',88,C[6]+.4,C[7]-C[6]-.3,.3,.32,att=.4)
# her voice on the phone: tender, one wrong note under it
for n,q in((65,.1),(69,.65),(72,1.2),(73,1.9)):P('pno',n,C[7]+q,2.4,.4,.7)
P('vc',53,C[7]+.1,C[8]-C[7],.35,.55,att=.4)
# the same tender words at the door: same notes, a half step low
for n,q in((64,.1),(68,.65),(71,1.2),(66,1.9)):P('pno',n-12,C[8]+q,2.4,.5,.8)
P('cbt',37,C[8],C[10]-C[8]-.12,.4,1.2,cres=(.4,1.6));X('bassdrum_rub1',C[8]+.3,.35);M('vat',(61,62),C[8]+.6,C[10]-C[8]-.7,.4,.5,cres=(.1,1.3));M('vnt',(79,80,85),C[9],C[10]-C[9]-.10,.6,.6,cres=(.1,1.7),rel=.05);X('susCymb1-cresc-Median',C[10]-.02,.6,end=True)
# both answer: almost bare, one low hit
z=C[10];P('pno',24,z,5,1.,1.5);X('BDrumNewhit_v7_rr1',z,.8);P('cb',36,z,C[12]-z,.5,1.2);P('solo',84,z+.2,C[11]-z,.35,.36,att=.3);P('solo',85,z+.2,C[11]-z,.35,.36,att=.3)
P('pno',25,C[11],4,1.,1.4);X('gongHit_f',C[11],.4,d=3.);M('tb',(49,50),C[11],C[12]-C[11],.6,.6,cres=(.2,1.2));M('vct',(49,50),C[11],C[12]-C[11],.6,.7,cres=(.4,1.3))
# running cellos to the door
x=C[12]+.05;k=0;pat=(38,38,39,38,38,41,39,38)
while x<C[14]-.2:
    f=(x-C[12])/(C[14]-C[12]);P('vcs',pat[k%8]+12,x,.35,.45+.5*f,.6+.7*f,pan=.15);(k%4==0) and P('cbs',38,x,.5,.6,.9);x+=.22;k+=1
M('vnt',(74,75),C[12]+.2,C[14]-C[12]-.35,.5,.5,cres=(.1,1.6))
# through the glass: one bowed note and nothing else
P('solo',86,C[14]+.2,C[15]-C[14]-.2,.35,.42,att=.4);P('solo',87,S['c2'][0]+.8,C[15]-S['c2'][0]-.8,.35,.45,att=.3);X('susCymb1-bow-3',C[14]+.1,.30,d=3.);X('alien1_pp',S['c2'][0]+.9,.35);P('cb',38,C[14],C[15]-C[14],.4,.9)
for z,q in((B1[0],.7),(B2[0],1.)):M('vct',(50,51,56),z,.45,.9,.8*q,rel=.1);P('pno',26,z,2,.9,1.2*q);X('BDrumNewhit_v7_rr2',z,.7*q)
# THE SCARE: everyone at once
z=C[16];d=C[17]-z;M('tb',(49,50,55),z,1.0,1.,1.);M('hn',(61,62,67),z,1.0,1.,.9);P('tu',32,z,1.4,1.,1.3);M('vnt',(82,83,88),z,d,1.,1.);M('vat',(75,76),z,d,1.,.9);M('vct',(61,62),z,d,1.,.9);P('pno',24,z,5,1.,1.8);P('pno',25,z,5,1.,1.6)
for n,g in(('BDrumNewhit_v7_rr1',1.2),('gongHit_fff',.9),('cymbal-crash1_ff',.7),('Anvil_Hit1_v3',.45),('alien1_ff',.45)):X(n,z,g,d=3.2)
# the warning
P('cb',38,C[17],C[20]-C[17],.5,1.1);P('vat',62,C[17]+.3,C[20]-C[17]-.4,.4,.45,cres=(.2,1.4));P('vat',63,C[18],C[20]-C[18]-.1,.4,.45,cres=(.2,1.4));P('pno',26,C[18],4,.9,1.2)
d=C[20]-C[19];M('vct',(50,51,56),C[19],d-.04,.8,.7,cres=(.3,1.6),rel=.05);M('vnt',(75,76,82),C[19]+.2,d-.24,.8,.6,cres=(.2,1.7),rel=.05);X('susCymb1-cresc-Short',C[20]-.02,.7,end=True)
z=C[20];P('tu',38,z,2.2,1.,1.4);M('tb',(50,45),z,1.8,.95,1.);P('cb',38,z,END-z,.8,1.4);P('pno',26,z,5,1.,1.7);X('gongHit_fff',z,.6,d=4.);X('BDrumNewhit_v7_rr2',z,1.2)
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
# rain on the window all through, thinner in the corridor
rn=bp(nz(END+1),900,7500)*.5+bp(nz(END+1),200,900)*.35;g=np.ones(len(rn))
for a,b,k in((C[6],C[7],.8),(C[8],C[14],.5),(C[9]+.9,C[11],.10),(C[14],C[17],.10),(C[17],END+1,.5)):g[int(a*R):int(b*R)]=k
rn*=uniform_filter1d(g,int(.05*R));add(dry,0,rn,.050,-.1)
for k in range(260):q=rg.uniform(0,END);t=T(.03);add(dry,q,np.sin(2*np.pi*rg.uniform(1400,3800)*t)*np.exp(-t*190),.028*g[int(q*R)],rg.uniform(-.8,.8))
# thunder with the lightning
def thunder(d=4):t=T(d);return lpf(nz(d),170)*np.exp(-t*.9)*(1+.8*np.sin(2*np.pi*2.3*t+1)*np.exp(-t))+.4*bp(nz(d),150,900)*np.exp(-t*5)
add(fx,C[6]+.6,thunder(),1.5)
def knock():t=T(.35);return (np.sin(2*np.pi*(150*t+5*(1-np.exp(-t*60))))*np.exp(-t*26)+.55*bp(nz(.35),250,1500)*np.exp(-t*55)+.35*np.sin(2*np.pi*318*t)*np.exp(-t*34))
for k in KH:add(fx,k,knock(),1.7)
for k in KN0:add(fx,k,knock(),1.0)
t=T(1.6);add(dry,0,bp(nz(1.6),700,5000)*(.4+.6*(rg.random(len(t))>.985)),.018)
for k in KN:add(fx,k,knock(),1.35)
for k in KE:add(fx,k,knock(),1.5)
# camera alert on the phone
for q,f in((.0,1318),(.12,1760)):t=T(.3);add(dry,C[18]+q,np.sin(2*np.pi*f*t)*np.exp(-t*16),.11)
# footsteps creaking to the door
def creak(d=.55):
    t=T(d);f=210+90*np.sin(2*np.pi*1.7*t)+60*t;p=np.cumsum(f)/R;return bp(np.sign(np.sin(2*np.pi*p))*(.4+.6*(rg.random(len(t))>.4)),350,2400)*np.sin(np.pi*t/d)**1.3
for j,q in enumerate(np.arange(C[13]+.15,C[14]-.3,.55)):t=T(.2);add(fx,q,np.sin(2*np.pi*74*t)*np.exp(-t*24),.55);(j%2==0) and add(fx,q+.05,creak(),.075,.15*(-1)**j)
add(fx,C[4]+.4,creak(.7),.07)
# lamp buzz + flicker outside
for a,b in((C[14],C[15]),B1,B2,(C[16],C[17])):
    d=b-a;t=T(d);add(dry,a,bp(np.tanh(4*np.sin(2*np.pi*100*t)),180,1600)*env(d,.02,.02)*(.7+.3*np.sin(2*np.pi*.9*t)),.030);add(fx,a,lpf(nz(d),110)*env(d,.05,.05),.45)
for q in(C[15],B1[0],B1[1],B2[0],B2[1],C[16]):t=T(.05);add(dry,q,bp(nz(.05),1500,8000)*np.exp(-t*90),.35)
# heart
x=C[8]+.2
while x<C[16]-.3:
    f=(x-C[8])/(C[16]-C[8]);t=T(.4);h=np.sin(2*np.pi*(44*t+3*(1-np.exp(-t*25))))*np.exp(-t*14);add(dry,x,h,.18+.36*f);add(dry,x+.22,h,.12+.26*f);x+=1.15-.45*f
for q,k in((0,1.1),(C[1],.35),(C[3],.6),(C[10],.9),(C[14],.45),(B2[0],.5),(C[16],1.25),(C[20],1.0)):add(fx,q,boom(),k)
add(fx,C[16]-.42,bp(nz(.42),200,5000)*(T(.42)/.42)**3,.5);add(fx,C[10]-.8,bp(nz(.8),200,4000)*(T(.8)/.8)**3,.3)
d=C[17]-C[16];t=T(d);add(fx,C[16],np.tanh(3*bp(nz(d),500,3200))*np.exp(-t*2.2),.30)
t=T(1.0);add(dry,C[19]+.6,bp(nz(1.0),700,3800)*(np.sin(2*np.pi*23*t)>.55)*env(1.0,.1,.1),.28)
fx=cv(fx,hallr,.22)+dry
# ---- voices
v=np.zeros((N,2));rms=lambda x:np.sqrt((x**2).mean())
def load(i):a,sr=sf.read(i+'.wav');a=resample_poly(a,147,80);return a/np.sqrt((a[abs(a)>.02]**2).mean())
def lev(a):e=np.sqrt(uniform_filter1d(a**2,int(.012*R))+1e-9);return a*uniform_filter1d(np.where(e>.9,(.9/e)**.55,1),int(.02*R))
def dees(a):h=bp(a,5200,9500);e=np.sqrt(uniform_filter1d(h**2,int(.006*R))+1e-9);return a-h*np.clip(1-(.16/np.maximum(e,.16)),0,.75)
def nar(a):
    a=hpf(a,62);a=a+.85*sosfiltfilt(butter(1,[80,170],'band',fs=R,output='sos'),a)-.22*sosfiltfilt(butter(1,[260,480],'band',fs=R,output='sos'),a)+.42*sosfiltfilt(butter(1,[2600,5200],'band',fs=R,output='sos'),a)+.15*hpf(a,9000)
    a=lev(dees(a));a=np.tanh(a*1.35)/1.2;return lev(a)
def breath(a,k):e=np.sqrt(uniform_filter1d(a**2,int(.02*R))+1e-9);return a+k*bp(rg.normal(size=len(a)),1800,7500)*e
def ph(a):b=bp(breath(a,.35),330,3600,3);b=np.tanh(b*1.8)/1.3;return lev(b*1.45)+bp(rg.normal(size=len(a)),500,3200)*.025
def dr(a):a=np.pad(a,(0,int(.5*R)));b=lpf(a,1150,2)*1.15+.10*bp(a,1500,3600);return lev(b*1.25)
wet={'N':(room,.10),'P':(room,.10),'D':(hallr,.42)}
for i,who,_,_,_ in V:
    a=load(i);j=S[i][0]
    for w in({'B':'PD'}.get(who,who)):
        x={'N':nar,'P':ph,'D':dr}[w](a)
        if i=='s1':y=resample_poly(a,13,10);x=np.zeros(max(len(a),len(y)));x[:len(a)]+=a;x[:len(y)]+=.8*y;x=lev(np.tanh(x*1.5))*1.7
        q=np.zeros((N,2));add(q,j+(.045 if who=='B' and w=='D' else 0),x,.115*{'N':1,'P':1.0,'D':1.08}[w]*(.78 if who=='B' else 1),{'N':0,'P':(-.12 if who!='B' else -.5),'D':(.10 if who!='B' else .5)}[w]);v+=cv(q,*wet[w])
a_,b_=int(C[4]*R),int(C[14]*R);mu*=.072/rms(mu[a_:b_]);fx*=.050/rms(fx[a_:b_])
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
LB={'N':'','P':'ANNA (PHONE): ','D':'ANNA (DOOR): ','B':'BOTH: '}
open('subs.srt','w').write('\n'.join(f"{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n{LB[WHO[c[0][3]]]}{' '.join(w[2] for w in c)}\n" for i,c in enumerate(CH)))
