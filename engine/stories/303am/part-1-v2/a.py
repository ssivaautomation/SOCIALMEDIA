import numpy as np,soundfile as sf,mido,subprocess
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,sosfiltfilt
from scipy.ndimage import uniform_filter1d
from tl import *
src=open('r.py').read();ns=dict(S=S,END=END,VO=VO,wt=wt);i=src.index("KN=[S['a5']");exec(src[i:src.index("NM={")],ns);globals().update({k:v for k,v in ns.items() if k[0]=='C' and k[1:].isdigit()});KN,KN0=ns['KN'],ns['KN0'];C={int(k[1:]):float(v) for k,v in ns.items() if k[0]=='C' and k[1:].isdigit()}
R=44100;N=int(R*(END+1.5));rg=np.random.default_rng(4)
import sys;sys.path.insert(0,'/home/claude/kit' if __import__('os').path.isdir('/home/claude/kit') else '.');from orch import play,shot
KH=ns['KH'];HK=float(ns['HK']);C[0]=float(ns['C0']);mu=np.zeros((N,2),np.float32)
P=lambda k,n,t,d,v=.6,g=1.,**q:play(mu,k,n,float(t),float(d),v,g,**q)
M=lambda k,nn,t,d,v=.6,g=1.,**q:[P(k,n,t,d,v,g,pan=q.pop('pan',0) if i==0 else 0,**q) for i,n in enumerate(nn)]
X=lambda n,t,g=1.,**q:shot(mu,n,float(t),g,**q)
# HOOK: hits on frame one, screams up to the knocks, stops dead
P('cbt',38,0,2.9,.9,1.5);P('tu',38,0,2.8,.7,.9);M('vct',(50,51),0,2.85,.8,.9,cres=(.35,1.3));M('vnt',(74,75,81),.1,2.75,.9,.8,cres=(.15,1.5));X('gongHit_f',0,.55,d=3.0);X('BDrumNewhit_v7_rr1',0,.9);X('susCymb1-bow-2',.2,.35,d=2.6);X('susCymb1-cresc-Short',KH[0]-.02,.5,end=True)
for k,q in zip(KH,(.7,.7,1.)):X('BDrumNewhit_v7_rr2',k,q)
P('cb',38,C[0]-.1,C[2]-C[0]+.4,.5,1.2,att=.2);P('vat',62,C[1],C[2]-C[1],.5,.55,cres=(.2,1.3));P('vat',63,C[1],C[2]-C[1],.5,.55,cres=(.2,1.3));P('pno',26,C[0],4,.8,1.2)
# 3:03 am: one lonely piano
P('vc',38,C[2],C[4]-C[2],.3,.7,att=.6)
for n,q in((74,.35),(77,1.15),(76,1.95),(69,2.75)):P('pno',n,C[2]+q,3,.35,.75)
X('susCymb1-bow-1',C[3],.16,d=2.)
# love: their theme, piano and a real violin
th=[(65,0),(69,.55),(72,1.1),(70,1.65),(69,2.4),(65,2.95),(67,3.5),(62,4.05)]
for n,q in th[:6]:P('pno',n,C[5]+.45+q,2.2,.4,.75)
P('va',60,C[5]+.4,3.0,.35,.5,att=.5);P('vc',53,C[5]+.4,3.0,.35,.55,att=.5)
for n,q in th[:7]:P('pno',n,C[6]+.1+q*.95,2.4,.45,.8)
for n,q,d in((77,.1,1.5),(74,1.6,1.1),(72,2.7,1.5)):P('solo',n,C[6]+q,d,.4,.55,att=.12)
for nn,q in(((46,53),0),((41,57),2.1)):M('vc',nn,C[6]+q,2.3,.4,.6,att=.35);P('va',62 if q==0 else 60,C[6]+q,2.3,.4,.55,att=.35)
# the knock: warmth gone. A drone that never settles, getting closer
P('cbt',38,C[7],C[12]-C[7]-.15,.4,1.3,cres=(.5,1.5));P('cb',33,C[7],C[11]-C[7],.5,1.1,att=.3);X('bassdrum_rub1',C[7]+.6,.35);X('bassdrum_rub3',C[9]+.2,.35)
M('vat',(62,63),C[8]+.5,C[11]-C[8]-.5,.4,.5,cres=(.1,1.));M('vnt',(80,81),C[9],C[12]-C[9]-.2,.4,.40,cres=(.1,1.6))
P('pno',26,C[9],4,.9,1.3);P('pno',27,C[10],4,.9,1.3);X('susCymb1-scrape1',C[10]+.3,.22);X('gongscrape_pp',C[8]+.2,.3)
st=(C[12]-C[11])/6
for k in range(6):M('vct',(50+k,51+k),C[11]+k*st,st,.55+.06*k,.55+.07*k,rel=.12);X('Timpani_Hit' if 0 else 'BDrumNewhit_v4_rr1',C[11]+k*st,.30+.05*k)
X('susCymb1-cresc-Median',C[12]-.02,.6,end=True)
# through the glass: almost nothing, one bowed note
P('solo',86,C[12]+.15,C[13]-C[12]-.2,.35,.42,att=.4);P('solo',87,C[12]+.9,C[13]-C[12]-1.,.35,.36,att=.4);X('susCymb1-bow-3',C[12]+.1,.30,d=3.);X('alien1_pp',C[12]+.3,.25);P('cb',38,C[12],C[13]-C[12],.4,.9)
# she talks: running cellos
x=C[13]+.1;k=0;pat=(38,38,39,38,38,41,39,38)
while x<C[17]-.12:
    f=(x-C[13])/(C[17]-C[13]);P('vcs',pat[k%8]+12,x,.35,.4+.5*f,.55+.6*f,pan=.15);(k%4==0) and P('cbs',38,x,.5,.6,.9);x+=.24;k+=1
P('cb',38,C[13],C[17]-C[13],.5,1.);M('vnt',(74,75),C[13]+.4,C[17]-C[13]-.5,.5,.45,cres=(.1,1.5));P('tb',50,C[16],C[17]-C[16],.6,.7,cres=(.3,1.3));P('pno',26,C[14],4,.95,1.3);X('gongHit_mf',C[16],.35,d=2.5)
d=C[18]-C[17];M('tb',(50,51),C[17],d,.6,.6,cres=(.2,1.4));P('tu',38,C[17],d,.6,.8,cres=(.4,1.3));X('gongscrape_mf',C[17]+.1,.4);X('susCymb1-bow-4',C[17]+.2,.35,d=2.5);P('pno',27,C[17],4,1.,1.4)
P('cb',33,C[18],C[19]-C[18],.4,1.1);P('solo',93,C[18]+.4,C[19]-C[18]-.5,.3,.28,att=.5)
# THE SCARE: everyone at once
z=C[20];M('tb',(50,51,56),z,1.0,1.,1.);M('hn',(62,63,68),z,1.0,1.,.9);P('tu',33,z,1.4,1.,1.3);M('vnt',(81,82,87),z,1.75,1.,1.);M('vat',(74,75),z,1.75,1.,.9);M('vct',(62,63),z,1.75,1.,.9);P('pno',24,z,5,1.,1.8);P('pno',25,z,5,1.,1.6)
for n,g in(('BDrumNewhit_v7_rr1',1.2),('gongHit_fff',.9),('cymbal-crash1_ff',.7),('Anvil_Hit1_v3',.45),('alien1_ff',.45)):X(n,z,g,d=3.2)
# the handle turns
d=C[22]-C[21];M('vct',(50,51,56),C[21],d-.04,.9,.8,cres=(.4,1.6),rel=.05);M('vnt',(75,76,82),C[21],d-.04,.9,.7,cres=(.3,1.7),rel=.05);X('susCymb1-cresc-Short',C[22]-.02,.8,end=True)
z=C[22];P('tu',38,z,2.2,1.,1.4);M('tb',(38+12,45),z,1.8,.95,1.);P('cb',38,z,END-z,.8,1.4);P('pno',26,z,5,1.,1.7);X('gongHit_fff',z,.6,d=4.);X('BDrumNewhit_v7_rr2',z,1.2)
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
for a,b,k in((C[7],C[12],.55),(C[12],C[13],.18),(C[14],C[15],.18),(C[17],C[18],.18),(C[19],C[21],.08),(C[21],END+1,.5)):g[int(a*R):int(b*R)]=k
rn*=uniform_filter1d(g,int(.05*R));add(dry,0,rn,.050,-.1)
for k in range(260):q=rg.uniform(0,END);t=T(.03);add(dry,q,np.sin(2*np.pi*rg.uniform(1400,3800)*t)*np.exp(-t*190),.028*g[int(q*R)],rg.uniform(-.8,.8))
# thunder with the lightning
def thunder(d=4):t=T(d);return lpf(nz(d),170)*np.exp(-t*.9)*(1+.8*np.sin(2*np.pi*2.3*t+1)*np.exp(-t))+.4*bp(nz(d),150,900)*np.exp(-t*5)
add(fx,C[3]+.55,thunder(),1.6);add(fx,C[18]+1.0,thunder(3),.6)
def knock():t=T(.35);return (np.sin(2*np.pi*(150*t+5*(1-np.exp(-t*60))))*np.exp(-t*26)+.55*bp(nz(.35),250,1500)*np.exp(-t*55)+.35*np.sin(2*np.pi*318*t)*np.exp(-t*34))
for k in KH:add(fx,k,knock(),1.7)
for k in KN0:add(fx,k,knock(),1.0)
t=T(2.8);add(dry,0,bp(nz(2.8),700,5000)*(.4+.6*(rg.random(len(t))>.985)),.018)
for k in KN:add(fx,k,knock(),1.35)
for k in(C[22]+2.6,C[22]+2.85,C[22]+3.1):add(fx,k,knock(),1.5)
# phone vibrating + ring
d=C[5]-C[4]-.1;t=T(d);buz=np.tanh(2.5*np.sin(2*np.pi*158*t))*((t%.55)<.40);add(dry,C[4],lpf(buz,900),.10);add(dry,C[4],(np.sin(2*np.pi*1046*t)+.6*np.sin(2*np.pi*1318*t))*((t%.28)<.11)*env(d,.01,.05),.045)
t=T(.09);add(dry,C[5]-.05,np.sin(2*np.pi*880*t)*np.exp(-t*30),.10)
# clock tick
x=C[2]
while x<C[4]:t=T(.03);add(dry,x,bp(nz(.03),1800,5200)*np.exp(-t*160),.22,.2);x+=.5
# footsteps creaking to the door
def creak(d=.55):
    t=T(d);f=210+90*np.sin(2*np.pi*1.7*t)+60*t;p=np.cumsum(f)/R;return bp(np.sign(np.sin(2*np.pi*p))*(.4+.6*(rg.random(len(t))>.4)),350,2400)*np.sin(np.pi*t/d)**1.3
for j,q in enumerate(np.arange(C[11]+.35,C[12]-.6,.60)):t=T(.2);add(fx,q,np.sin(2*np.pi*74*t)*np.exp(-t*24),.55);(j%2==0) and add(fx,q+.05,creak(),.075,.15*(-1)**j)
add(fx,C[9]+.6,creak(.7),.07)
# lamp buzz + flicker outside
for a,b in((C[12],C[13]),(C[14],C[15]),(C[17],C[18]),(C[19],C[21])):
    d=b-a;t=T(d);add(dry,a,bp(np.tanh(4*np.sin(2*np.pi*100*t)),180,1600)*env(d,.02,.02)*(.7+.3*np.sin(2*np.pi*.9*t)),.030);add(fx,a,lpf(nz(d),110)*env(d,.05,.05),.45)
for q in(C[19]+.32,C[19]+.52,C[19]+.66,C[20]):t=T(.05);add(dry,q,bp(nz(.05),1500,8000)*np.exp(-t*90),.35)
# heart
x=C[7]+.4
while x<C[19]:
    f=(x-C[7])/(C[19]-C[7]);t=T(.4);h=np.sin(2*np.pi*(44*t+3*(1-np.exp(-t*25))))*np.exp(-t*14);add(dry,x,h,.16+.34*f);add(dry,x+.22,h,.11+.24*f);x+=1.15-.45*f
for q,k in((0,1.0),(HK,.7),(C[1],.35),(C[12],.45),(C[17],.6),(C[20],1.25),(C[22],1.0)):add(fx,q,boom(),k)
d=C[20]-C[19];add(fx,C[20]-.9,bp(nz(.9),200,5000)*(T(.9)/.9)**3,.5)
# breath behind the peephole in the scare, handle, latch
d=C[21]-C[20];t=T(d);add(fx,C[20],np.tanh(3*bp(nz(d),500,3200))*np.exp(-t*2.2),.35)
t=T(1.1);add(dry,C[21]+.12,bp(nz(1.1),700,3800)*(np.sin(2*np.pi*23*t)>.55)*env(1.1,.1,.1),.30);add(fx,C[21]+1.15,knock(),.5);t=T(.08);add(dry,C[21]+1.12,bp(nz(.08),1500,7000)*np.exp(-t*70),.7)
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
        x={'N':nar,'P':ph,'D':dr}[w](a);q=np.zeros((N,2));add(q,j+(.045 if who=='B' and w=='D' else 0),x,.115*{'N':1,'P':1.0,'D':1.08}[w]*(.78 if who=='B' else 1),{'N':0,'P':(-.12 if who!='B' else -.5),'D':(.10 if who!='B' else .5)}[w]);v+=cv(q,*wet[w])
a_,b_=int(C[8]*R),int(C[18]*R);mu*=.072/rms(mu[a_:b_]);fx*=.050/rms(fx[a_:b_])
act=uniform_filter1d(np.clip(uniform_filter1d(abs(v).max(1),int(.10*R))*28,0,1),int(.2*R));mu*=(1-.50*act)[:,None];fx*=(1-.42*act)[:,None]
n=int(END*R)
for _ in range(3):
    bed=mu+fx;eg=np.zeros(N)
    for i,(a,b) in S.items():
        x,y=int(a*R),int(b*R);r=20*np.log10(rms(v[x:y])/rms(bed[x:y]));need=9 if i!='b5' else 5.5
        if r<need:eg[max(0,x-int(.06*R)) if i!='b5' else x:y+int(.05*R)]=r-need
        print(i,round(r,1),end=' ')
    print();g=10**(uniform_filter1d(eg,int(.16*R))/20);mu*=g[:,None];fx*=g[:,None]
fo=np.ones(n);fo[-int(.25*R):]=np.linspace(1,0,int(.25*R))
for nm,b in(('narration',v),('music',mu),('effects',fx)):sf.write(f'stem_{nm}.wav',b[:n]*fo[:,None]*.9,R)
sf.write('mix.wav',np.tanh((v+mu+fx)[:n]*1.1)*fo[:,None],R)
ts=lambda t:f"{int(t//3600):02}:{int(t//60)%60:02}:{int(t%60):02},{int(t%1*1000):03}"
LB={'N':'','P':'ANNA (PHONE): ','D':'ANNA (DOOR): ','B':'BOTH: '}
open('subs.srt','w').write('\n'.join(f"{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n{LB[WHO[c[0][3]]]}{' '.join(w[2] for w in c)}\n" for i,c in enumerate(CH)))
