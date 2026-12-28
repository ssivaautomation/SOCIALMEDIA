import numpy as np,soundfile as sf,mido,subprocess,sys
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,sosfiltfilt
from scipy.ndimage import uniform_filter1d
from tl import *
sys.argv=['x','none'];src=open('r.py').read();ns=dict(S=S,END=END,wt=wt);i=src.index("NV=wt(");exec(src[i:src.index('def frame')],ns)
NV,A0,L0,L1,C0,C1,D0,D1,W0,G0,G1,B0,M0,M1,GN,X0,X1,J0,J1,N0,E0,CUT=[ns[k] for k in 'NV A0 L0 L1 C0 C1 D0 D1 W0 G0 G1 B0 M0 M1 GN X0 X1 J0 J1 N0 E0 CUT'.split()]
R=44100;N=int(R*(END+1));rg=np.random.default_rng(3)
# ---- orchestra
ev=[];CHN={}
def note(p,n,t,d,v,cc=None):
    ch=CHN.setdefault(p,[x for x in range(16) if x!=9][len(CHN)]);ev.append((t,1,ch,n,v));ev.append((t+d,0,ch,n,0))
def swell(p,t0,t1,a,b):
    ch=CHN.setdefault(p,[x for x in range(16) if x!=9][len(CHN)])
    for k in range(25):ev.append((t0+(t1-t0)*k/24,2,ch,11,int(a+(b-a)*k/24)))
def chord(p,ns_,t,d,v):[note(p,n,t,d,v) for n in ns_]

STR,SLO,CHO,BRA,HRN,TIM,TAI,PNO,CBS,TRM,HRP,PIZ,BOX,CEL=48,49,52,61,60,47,116,0,43,44,46,45,10,42
TBN,MAR,GLO,FLT=BRA,PIZ,BOX,STR # share a channel (15 available)
# the lullaby (original): hidden in the opening, whole in the dream, resolved at the end
LUL=((76,0,1),(74,1,.5),(71,1.5,1.5),(67,3,1),(69,4,.5),(71,4.5,1.5),(76,6,1),(79,7,.5),(78,7.5,1.5),(74,9,1),(71,10,.5),(74,10.5,1.5))
def lull(p,t,b,v,n=99,tr=0,stop=1e9):
    for a,s,d in LUL[:n]:
        if t+s*b<stop:note(p,a+tr,t+s*b,min(d*b*1.5,stop-t-s*b+.3),v)
# A: dark breath, then the eye
swell(TRM,0,NV,40,120);chord(TRM,(52,55,59,63),0,NV-.03,95);note(PNO,28,0,2.2,80)
note(TAI,38,NV,2,127);note(TIM,40,NV,2,127);note(TBN,28,NV,1.6,125);swell(BRA,NV,A0,127,60);chord(BRA,(40,47,52,59,63),NV,A0-NV-.05,112);chord(STR,(76,79,83,87),NV,.35,120);note(PNO,88,wt('again','l1'),1.6,80);note(PNO,83,wt('again','l1')+.28,1.4,66)
# B: the gift. Pizzicato lights popping on
G_=(55,59,62,67,71,74,79,83);x=A0;k=0
while x<L0-.05:
    note(PIZ,G_[(k*3)%8],x,.2,60+k*2);k%2 or note(GLO,G_[(k*5)%8]+12,x+.09,.5,48+k);x+=.21-.004*k;k+=1
swell(SLO,A0,L0,40,105);chord(SLO,(43,55,62,71),A0,1.25,72);chord(SLO,(45,57,64,72),A0+1.25,L0-A0-1.25,80)
# C: lanterns, wide and warm
pr=((43,55,59,66,74),(48,55,64,67,71),(40,52,59,67,74),(45,57,64,67,73));q=(C0-L0)/4
for j,n in enumerate(pr):
    t=L0+j*q;chord(SLO,n[1:],t,q-.03,86+j*5);note(CEL,n[0],t,q,82);j>1 and chord(HRN,n[1:4],t,q-.05,66+j*4)
    for z in range(8):note(HRP,(n[1:]*2)[z]+(12 if z>3 else 0),t+z*q/8,1.1,58+z*2)
swell(SLO,L0,C0,70,120);swell(CHO,L1,C0,40,105);chord(CHO,(62,67,71),L1,C0-L1,74)
# D: the city that never stops
x=C0;k=0;rt=(52,52,48,48,50,50,52,55);st=(D0-C0)/32
while k<32:
    r=rt[k//4]+(2 if C1<=x else 0);note(STR,r+(0,7,12,7,16 if r%12 in(0,2,7) else 15,12,7,12)[k%8],x,st*.7,78+k);k%2 or note(CBS,r-12,x,st*1.3,92);note(MAR,r+12+(0,7,12,3 if r%12==4 else 4)[k%4],x,.2,62+k//2);k%4 or note(TAI,45,x,.4,70+k);x+=st;k+=1
chord(HRN,(57,62,66),C1,D0-C1-.1,92);chord(BRA,(50,57,62),C1,1.1,80);note(TIM,38,C1,1.2,105)
# E: the engine that will not cool
x=D0;k=0;bt=.43
while x<W0-.05:
    f=(x-D0)/(W0-D0);note(TIM,40,x,.3,int(56+50*f));note(TIM,40,x+bt*.32,.3,int(38+42*f))
    for z in range(2 if f<.45 else 4):note(CBS if z%2==0 else CEL,(40,41,40,43)[(k+z)%4],x+z*bt/(2 if f<.45 else 4),.15,int(58+48*f))
    x+=bt;k+=1
swell(SLO,D0,W0,35,120)
for j,(a,b,n) in enumerate(((D0,D1,(52,59,62)),(D1,D1+1.9,(53,60,64,69)),(D1+1.9,W0,(52,59,64,68,71)))):chord(SLO,n,a,b-a,70+j*12)
swell(BRA,D1+1.2,W0,40,125);chord(BRA,(40,47,52,56),D1+1.9,W0-D1-1.9,98);q=wt('third','l5');note(TAI,40,q,1.5,118);chord(TRM,(76,77,83),q-.6,1.6,72)
# F: eight billion, marching
st=(G0-W0)/16
for k in range(16):
    x=W0+k*st;r=(45,45,41,41,48,48,40,40)[k//2];note(TAI,41 if k%4 else 36,x,.4,96+(k%4==0)*22+k//2);note(CBS,r-0,x,st*.6,110);note(STR,r+(12,19)[k%2],x,st*.6,104);note(STR,r+(24,28 if r in(41,48,40) else 27)[k%2],x+st/2,st*.4,98)
for j,n in enumerate(((57,60,64,69),(53,60,65,69),(55,60,64,72),(56,59,64,71))):chord(BRA,n,W0+j*4*st,4*st-.04,100+j*6);chord(CHO,tuple(z+12 for z in n[1:]),W0+j*4*st,4*st-.04,88+j*9)
swell(BRA,W0,G0,90,127);swell(CHO,W0,G0,80,127);note(TAI,36,G0,2,125);note(TIM,33,G0,2,118)
# G: the stars go out one by one
swell(STR,G0,B0,112,18);chord(STR,(69,72,76,81),G0,1.5,88);chord(STR,(67,71,76,79),G0+1.5,1.2,76);chord(STR,(65,69,72,76),G0+2.7,B0-G0-2.8,64);swell(CHO,G0,B0,90,15);chord(CHO,(57,64,69),G0,B0-G0-.2,66)
for k,(n,d) in enumerate(((100,.1),(96,.4),(93,.75),(91,1.2),(88,1.75),(84,2.45),(83,3.25))):note(GLO,n-12,G0+d,1.5,74-k*6)
# H: an empty bed. A music box tries to remember
lull(BOX,B0+.25,.40,50,5)
# I: the dream
swell(CHO,M0,GN,95,122);swell(SLO,M0,GN,90,122);q=(GN-M0)/3
for j,n in enumerate(((48,55,59,64,66,71),(47,55,59,62,67,74),(48,55,60,64,69,76))):chord(SLO,n,M0+j*q,q-.02,96);chord(CHO,n[2:5],M0+j*q,q-.02,98);chord(HRN,n[1:4],M0+j*q,q-.02,76);note(CEL,n[0]-12,M0+j*q,q,95)
for k in range(int((GN-M0)/.15)):note(HRP,(67,71,74,78,79,83,86,90,86,83,79,78)[k%12],M0+k*.15,1.1,60+(k%4==0)*10)
lull(BOX,M0+.12,(GN-M0)/12.4,102,tr=12,stop=GN);lull(FLT,M0+.12,(GN-M0)/12.4,84,stop=GN);note(TIM,36,M0,2,100);note(TAI,40,M0,2,105)
note(PNO,28,GN+.1,3,112);note(PNO,29,GN+.1,3,86)
# J: half a billion years, slowly
swell(CEL,X0,J0,45,115);note(CEL,40,X0,J0-X0,86);note(CEL,47,X0+.8,J0-X0-.8,76);swell(CHO,X0,J0,15,115);chord(CHO,(52,59),X0,X1-X0,68);chord(CHO,(55,60,64),X1,1.7,78);chord(CHO,(57,62,66),X1+1.7,J0-X1-1.7,88)
for k in range(24):f=k/24;note(HRP,(52,59,64,66,71,76)[k%6]+(12 if k>11 else 0),X0+.3+k*(J0-X0-.4)/24,1.3,int(42+30*f))
swell(SLO,X1,J0,30,122);chord(SLO,(48,55,64,71),X1,1.7,80);chord(SLO,(50,57,62,69),X1+1.7,J0-X1-1.7,92)
for k in range(10):note(TIM,45 if k<6 else 38,J0-1.2+k*.12,.2,40+k*8)
# K: the reveal, lullaby in full orchestra
note(TAI,36,J0,2.5,127);note(TIM,43,J0,2,125);q=(N0-J0)/3;lull(HRN,J0,(N0-J0)/12.2,118,tr=-12);lull(STR,J0,(N0-J0)/12.2,116);swell(STR,J0,N0,122,127);swell(HRN,J0,N0,122,127)
for j,n in enumerate(((43,55,62,67,71),(48,55,60,64,72),(50,57,62,66,74))):chord(BRA,n[:4],J0+j*q,q-.03,98);chord(CHO,n[2:],J0+j*q,q-.03,112);chord(SLO,n,J0+j*q,q-.03,104);note(TIM,n[0]-(12 if j else 0),J0+j*q,1.2,110)
swell(BRA,J0,N0,105,122);note(TAI,38,J1,2,112)
for k in range(24):note(HRP,(67,71,74,79,83,86)[k%6],J0+k*(N0-J0)/24,.9,74)
# L: lights out
swell(SLO,N0,E0,95,35);chord(SLO,(40,52,59,67),N0,1.3,78);chord(SLO,(48,55,64,71),N0+1.3,E0-N0-1.3,66)
for n,d in((83,.1),(79,.6),(78,1.05),(76,1.55),(71,2.0)):note(PNO,n,N0+d,2,62)
for k in range(9):note(GLO,(79,83,86,91,95,90,98,95,103)[k]-(12 if k<8 else 24),N0+.8+k*.19,1.3,34+k*3)
# M: close your eyes
swell(SLO,E0,END-.3,45,15);chord(SLO,(43,50,59,62),E0,END-E0-.4,56);lull(BOX,E0+.15,.36,72,6)
for n,d in((43,.15),(50,.5),(59,.85),(62,1.2)):note(PNO,n,E0+d,3,50)
c=wt('eyes','l14')
for n,d in((67,.55),(71,.75),(79,.95)):note(PNO,n,c+d,2.2,54);note(BOX,n+12,c+d,2,50)
m=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=1000000))
for p,ch in CHN.items():tr.append(mido.Message('program_change',channel=ch,program=p));tr.append(mido.Message('control_change',channel=ch,control=91,value=70));tr.append(mido.Message('control_change',channel=ch,control=10,value={TRM:40,STR:50,CBS:84,HRN:44,BRA:80,PNO:60,HRP:90}.get(p,64)))
last=0
for t,k,ch,a,b in sorted(ev,key=lambda e:(e[0],e[1])):
    tk=int(max(t,0)*480);d=tk-last;last=tk
    tr.append(mido.Message('control_change',channel=ch,control=a,value=max(0,min(127,b)),time=d) if k==2 else mido.Message('note_on' if k else 'note_off',channel=ch,note=a,velocity=max(1,min(127,b)) if k else 0,time=d))
m.save('m.mid');subprocess.run('fluidsynth -ni -g 0.5 -r 44100 -o synth.polyphony=512 -o synth.reverb.room-size=0.85 -o synth.reverb.level=0.75 -F m.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 m.mid'.split(),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
mu,_=sf.read('m.wav');mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N]
T=lambda d:np.arange(int(d*R))/R
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x);lp_=lambda x,a:sosfilt(butter(2,a,'low',fs=R,output='sos'),x)
ir=rg.normal(size=(int(2.6*R),2))*np.exp(-T(2.6)*2.6)[:,None];ir=np.stack([lp_(ir[:,k],5200) for k in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rev=lambda x,k:x+k*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
mu=rev(mu,.28)
fx=np.zeros((N,2))
def add(b,t,s,k=1,pan=0):
    i=int(t*R)
    if i<0:s=s[-i:];i=0
    s=s[:max(0,len(b)-i)];b[i:i+len(s),0]+=s*k*(1-max(0,pan));b[i:i+len(s),1]+=s*k*(1+min(0,pan))
nz=lambda d:rg.normal(size=int(d*R))
def boom(d=3,f=30,b=70):t=T(d);return np.tanh(1.6*np.sin(2*np.pi*(f*t+(b-f)/9*(1-np.exp(-t*9))))*np.exp(-t*1.7))+.35*lp_(nz(d),420)*np.exp(-t*4)
def whoosh(d,a=250,b=5000):t=T(d);return bp(nz(d),a,b)*np.sin(np.pi*(t/d)**1.4)**2
def sw(d,p=2):return (T(d)/d)**p
def env(d,a,r):t=T(d);return np.minimum(1,t/a)*np.minimum(1,(d-t)/r)

# --- effects
hb=lambda:(lambda t:np.sin(2*np.pi*(44*t+3*(1-np.exp(-t*25))))*np.exp(-t*14))(T(.4))
def clunk(f=90,d=.5):t=T(d);return np.sin(2*np.pi*f*t)*np.exp(-t*16)+.6*bp(nz(d),700,3800)*np.exp(-t*55)+.35*np.sin(2*np.pi*100*t)*np.exp(-t*5)*(1+.4*np.sin(2*np.pi*200*t))*.4
def tick(f=2600):t=T(.06);return bp(nz(.06),f*.7,f*1.6)*np.exp(-t*140)
add(fx,0,hb(),.9);add(fx,.24,hb(),.6);add(fx,0,bp(nz(NV+.02),200,5000)*sw(NV+.02,3),.55);add(fx,NV,boom(2.4,28,100),1.0);add(fx,NV-.03,whoosh(.35,900,9000),.6);add(fx,NV+.7,hb(),.55);add(fx,NV+.94,hb(),.4)
for k in range(13):f=k/12;add(fx,A0+.12+2.1*f**.8,clunk(rg.uniform(70,130)),.30+.2*f,rg.uniform(-.7,.7))
add(fx,A0,lp_(nz(L0-A0),500)*sw(L0-A0,1.5),.35)
add(fx,L0-.2,whoosh(1.5,150,1800),.35);d=C0-L0;add(fx,L0,bp(nz(d),150,900)*env(d,.8,.5)*(.6+.4*np.sin(2*np.pi*.4*T(d))),.10)
for k in range(14):t=T(1.2);f=1200*2**(rg.integers(0,12)/12);add(fx,L0+.9+rg.uniform(0,2.8),np.sin(2*np.pi*f*t)*np.exp(-t*5),.03,rg.uniform(-.8,.8))
d=D0-C0;add(fx,C0,bp(nz(d),90,1100)*env(d,.1,.1),.32)
for q_,p in((C0+.2,-.7),(C0+.9,.7),(C0+1.5,-.5),(C1+.35,.7),(C1+1.0,-.7),(C1+1.55,.5)):add(fx,q_,whoosh(.8,180,2600),.42,p)
t=T(.5)
for q_,p in((C0+.55,.6),(C1+.8,-.6)):add(fx,q_,np.tanh(3*(np.sin(2*np.pi*392*t)+np.sin(2*np.pi*494*t)))*env(.5,.02,.25),.035,p)
add(fx,C1-.02,boom(1.4,40,90),.45);add(fx,C1-.1,whoosh(.4,1000,9000),.35)
ig=wt('powers','l5')-.2;add(fx,ig,whoosh(1.2,90,1800),.7);add(fx,ig+.15,boom(1.8,32,70),.5);d=W0-ig;add(fx,ig,bp(nz(d),70,650)*env(d,.6,.1)*(.7+.3*uniform_filter1d(nz(d),2500)*40),.32)
for k in range(70):add(fx,ig+rg.uniform(.1,d-.1),tick(rg.uniform(1500,4200)),rg.uniform(.08,.35),rg.uniform(-.6,.6))
x=D0
while x<W0:add(fx,x,hb(),.6);add(fx,x+.14,hb(),.4);x+=.43
d=G0-W0;t=T(d);add(fx,W0,(np.tanh(2.5*np.sin(2*np.pi*38*t+1.5*np.sin(2*np.pi*19*t)))*.35+bp(nz(d),60,500)*(.6+.4*np.sin(2*np.pi*13*t)))*env(d,.15,.05),.42);add(fx,W0,bp(nz(d),2500,8000)*env(d,.2,.1)*(.5+.5*np.sin(2*np.pi*.6*t)),.08)
add(fx,W0,boom(2,30,80),.7);add(fx,G0,boom(3,26,75),.75)
d=B0-G0;add(fx,G0,bp(nz(d),200,1300)*env(d,.5,.6)*(.55+.45*np.sin(2*np.pi*.25*T(d))),.14)
for k in range(7):add(fx,G0+.5+k*.45,whoosh(.35,3000,9000),.06,rg.uniform(-.8,.8))
d=M0-B0;add(fx,B0,lp_(nz(d),320)*env(d,.3,.3),.16)
for k in range(5):add(fx,B0+.2+k*.5,tick(1900 if k%2 else 2500),.55,.35)
add(fx,M0-.6,whoosh(.75,200,7000),.35);add(fx,M0,boom(2.6,33,90),.8);d=GN-M0;add(fx,M0,bp(nz(d),250,1500)*env(d,.4,.3)*(.6+.4*np.sin(2*np.pi*.3*T(d))),.12)
for q_,f0,f1,p in((M0+1.0,150,310,-.4),(M1+.5,240,120,-.5)): # the whale
    d=1.5;t=T(d);f=f0+(f1-f0)*np.sin(np.pi*.5*t/d)**2+9*np.sin(2*np.pi*5*t);ph=2*np.pi*np.cumsum(f)/R;add(fx,q_,(np.sin(ph)+.45*np.sin(2*ph)+.2*np.sin(3*ph))*env(d,.35,.7),.17,p)
add(fx,GN-.05,boom(1.6,38,120),.95);add(fx,GN-.05,bp(nz(.4),150,2500)*np.exp(-T(.4)*22),1.1);t=T(1.0);add(fx,GN,np.sin(2*np.pi*np.cumsum(420*np.exp(-t*4)+30)/R)*np.exp(-t*3),.22)
d=J0-X0;add(fx,X0,lp_(nz(d),260)*env(d,.9,.1),.55);add(fx,X0,whoosh(1.6,60,600),.4);d=N0-J0;add(fx,J0,lp_(nz(d),260)*env(d,.1,.4),.5);add(fx,J0,boom(3,30,85),.9);add(fx,J1,boom(2.2,34,85),.6);add(fx,J1-.4,whoosh(.6,120,2500),.35)
for k in range(60):
    t=T(.09);f=rg.uniform(380,1100);add(fx,X0+.3+rg.uniform(0,N0-X0-.6),np.sin(2*np.pi*(f*t+f*3*t*t))*np.sin(np.pi*t/.09)**2,rg.uniform(.02,.07),rg.uniform(-.7,.7))
for k in range(9):f=k/8;add(fx,N0+.1+1.75*f,clunk(120-60*f,.6),.55-.15*f,rg.uniform(-.7,.7))
t=T(1.9);add(fx,N0+.1,np.sin(2*np.pi*np.cumsum(100*np.exp(-t*.8))/R)*env(1.9,.05,.9),.22)
c=wt('close','l14');d=1.7;add(fx,wt('eyes','l14')+.35,bp(nz(d),350,2600)*np.sin(np.pi*(T(d)/d)**.7)**2,.13);add(fx,c+1.25,boom(1.2,34,60),.45);add(fx,END-.62,hb(),.4);add(fx,END-.38,hb(),.28)
for q_ in CUT:
    if q_ not in(X0,M0,E0,B0):add(fx,q_-.14,whoosh(.3,600,6000),.08)
fx=rev(fx,.22)
# hard silence at the blackout
def gate(b,k):
    a,z=int((GN+.55)*R),int(X0*R);e=np.ones(N);n=int(.05*R);e[a:a+n]=np.linspace(1,k,n);e[a+n:z-n*4]=k;e[z-n*4:z]=np.linspace(k,1,n*4);return b*e[:,None]
mu=gate(mu,.03)
# ---- narration chain
v=np.zeros(N)
for i,_,_,_ in V:
    a,sr=sf.read(i+'.wav');a=resample_poly(a,147,80);a/=np.sqrt((a[abs(a)>.02]**2).mean());k=.12*{'l1':1.12,'l8':.9,'l13':.95,'l14':.95}.get(i,1);j=int(S[i][0]*R);v[j:j+len(a)]+=a*k
v=sosfilt(butter(2,62,'high',fs=R,output='sos'),v);v=v+.55*sosfiltfilt(butter(1,[85,190],'band',fs=R,output='sos'),v)+.30*bp(v,2600,6500)
e=np.sqrt(uniform_filter1d(v**2,int(.012*R))+1e-9);thr=.11;gn=np.where(e>thr,(thr/e)**.55,1);v=v*uniform_filter1d(gn,int(.02*R));v=np.tanh(v*1.9)/1.9
vs=np.stack([v,v],1);wet=np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1);late=np.ones(N)*.075;late[int(S['l9'][0]*R):int(S['l11'][0]*R)]=.20;late[int(S['l14'][0]*R):]=.13;vs=vs+wet*late[:,None]
# levels + ducking
rms=lambda x:np.sqrt((x**2).mean());mu*=.085/rms(mu[int(W0*R):int(G0*R)]);fx*=.050/rms(fx[int(W0*R):int(G0*R)])
act=np.clip(uniform_filter1d(abs(v),int(.10*R))*26,0,1);act=uniform_filter1d(act,int(.22*R));mu*=(1-.60*act)[:,None];fx*=(1-.45*act)[:,None]
eg=np.zeros(N)
for i,db in dict(l1=-3.4,l6=-4.3,l9=-4.2,l10=-4.0,l12=-6.2,l7=2,l8=6,l11=3,l13=2.5,l14=5).items():
    x,y=int((S[i][0]-.1)*R),int((S[i][1]+.1)*R);eg[max(x,0):y]=db
eg=10**(uniform_filter1d(eg,int(.3*R))/20);mu*=eg[:,None];fx*=eg[:,None]
n=int(END*R);fo=np.ones(n);fo[-int(.45*R):]=np.linspace(1,0,int(.45*R))
for nm,b in(('narration',vs),('music',mu),('effects',fx)):sf.write(f'stem_{nm}.wav',(b[:n]*fo[:,None])*.9,R)
mix=(vs+mu+fx)[:n]*fo[:,None];sf.write('mix.wav',np.tanh(mix*1.05),R)
q=act[:n]>.8;bed=mu[:n]+fx[:n];print('voice over bed dB',20*np.log10(rms(vs[:n][q])/rms(bed[q])))
for i,(a,b) in S.items():
    x,y=int(a*R),int(b*R);print(i,round(20*np.log10(rms(vs[x:y])/rms(bed[x:y])),1),end=' ')
ts=lambda t:f"{int(t//3600):02}:{int(t//60)%60:02}:{int(t%60):02},{int(t%1*1000):03}"
open('subs.srt','w').write('\n'.join(f"{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n{' '.join(w[2] for w in c)}\n" for i,c in enumerate(CH)))
