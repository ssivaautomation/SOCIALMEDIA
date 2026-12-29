import numpy as np,soundfile as sf,mido,subprocess
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,sosfiltfilt
from scipy.ndimage import uniform_filter1d
from tl import *
src=open('r.py').read();ns=dict(S=S,END=END,VO=VO,wt=wt);i=src.index("KN=[S['a5']");exec(src[i:src.index("NM={")],ns);globals().update({k:v for k,v in ns.items() if k[0]=='C' and k[1:].isdigit()});KN,KN0=ns['KN'],ns['KN0'];C={int(k[1:]):float(v) for k,v in ns.items() if k[0]=='C' and k[1:].isdigit()}
R=44100;N=int(R*(END+1.5));rg=np.random.default_rng(4);ev=[];CHN={}
def cho(p):return CHN.setdefault(p,[x for x in range(16) if x!=9][len(CHN)])
def note(p,n,t,d,v):t=float(t);ev.append((t,1,cho(p),n,v));ev.append((t+d,0,cho(p),n,0))
def swell(p,a,b,x,y):
    for k in range(25):ev.append((float(a+(b-a)*k/24),2,cho(p),11,int(x+(y-x)*k/24)))
def chord(p,nn,t,d,v):[note(p,n,t,d,v) for n in nn]
SLO,CHOI,TRM,CBS,PNO,TIM,TAI,CEL,BRA=49,52,44,43,0,47,116,8,61
swell(SLO,0,C[2],60,110);chord(SLO,(26,38,45),0,C[2],85);swell(TRM,0,C[2],25,115);chord(TRM,(75,76),0,C[2]-.1,85);note(TAI,34,C[1],2,120);note(PNO,26,C[1],3,105)
swell(SLO,C[2],C[4],50,40);chord(SLO,(33,45),C[2]+.1,C[4]-C[2],62);note(PNO,81,C[2]+.5,2,50);note(PNO,80,C[2]+2.1,2,48)
# their theme: warm, small
th=[(65,0),(69,.55),(72,1.1),(70,1.65),(69,2.4),(65,2.95),(67,3.5),(62,4.05)]
for n,q in th:note(PNO,n,C[5]+.6+q,1.8,54)
for n,q in th[:7]:note(PNO,n,C[6]+.15+q*.95,1.8,62);note(CEL,n+12,C[6]+.15+q*.95,1.2,38)
swell(SLO,C[5],C[7],35,85);chord(SLO,(41,53,60,65),C[5]+.4,2.6,60);chord(SLO,(46,53,58,65),C[6]-.1,2.3,66);chord(SLO,(41,53,57,60),C[6]+2.2,max(.4,C[7]-C[6]-2.3),64)
# dread, always growing
swell(SLO,C[7],C[12],55,110);chord(SLO,(26,38),C[7]+.05,C[11]-C[7],78);chord(SLO,(27,39,45),C[11],C[12]-C[11]-.1,88);swell(TRM,C[8],C[12],10,95);chord(TRM,(80,81),C[8]+.6,C[12]-C[8]-.7,62)
note(PNO,28,C[9],3,95);note(PNO,27,C[10],3,92)
note(TAI,34,C[12],1.5,105);swell(CHOI,C[12],C[13],70,40);chord(CHOI,(50,51,57),C[12],C[13]-C[12],72)
swell(TRM,C[13],C[17],20,105);chord(TRM,(75,76,81),C[13]+.2,C[17]-C[13]-.3,62);chord(SLO,(26,33,38),C[13],C[17]-C[13],82);note(PNO,26,C[14],3,98);note(PNO,87,wt("don't",'b3'),2,70)
note(TAI,33,C[17],2,115);swell(BRA,C[17],C[18],20,90);chord(BRA,(26,33,38),C[17],C[18]-C[17]-.1,72);swell(CHOI,C[17],C[18],40,100);chord(CHOI,(51,52,57,58),C[17],C[18]-C[17]-.1,75)
chord(CBS,(26,),C[18],C[19]-C[18],80);swell(TRM,C[18],C[19],15,60);chord(TRM,(87,88),C[18]+.3,C[19]-C[18]-.4,50)
# jump, then stop
chord(BRA,(38,44,50,51,57),C[20],1.1,127);chord(TRM,(74,75,80,81,86),C[20],C[21]-C[20]-.1,127);chord(CHOI,(62,63,68,69),C[20],1.6,125);note(TAI,31,C[20],2,127);note(TIM,30,C[20],2,127);note(PNO,21,C[20],4,127)
swell(TRM,C[21],C[22],40,127);chord(TRM,(75,76,82),C[21],C[22]-C[21]-.05,85);swell(BRA,C[21],C[22],20,120);chord(BRA,(26,33,39),C[21],C[22]-C[21]-.05,95)
note(TAI,31,C[22],3,127);note(TIM,26,C[22],3,125);chord(BRA,(26,38,45),C[22],1.6,118);note(PNO,26,C[22],4,115)
for n,q in th[:4]:note(CEL,n+11,C[22]+1.2+q*1.05,1.6,60)
chord(SLO,(26,38,39),C[22]+.5,END-C[22]-.7,72)
m=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=1000000))
for p,ch in CHN.items():tr.append(mido.Message('program_change',channel=ch,program=p));tr.append(mido.Message('control_change',channel=ch,control=91,value=85))
last=0
for t,k,ch,a,b in sorted(ev,key=lambda e:(e[0],e[1])):
    tk=int(max(t,0)*480);d=tk-last;last=tk;tr.append(mido.Message('control_change',channel=ch,control=a,value=max(0,min(127,b)),time=d) if k==2 else mido.Message('note_on' if k else 'note_off',channel=ch,note=a,velocity=max(1,min(127,b)) if k else 0,time=d))
m.save('m.mid');subprocess.run('fluidsynth -ni -g 0.5 -r 44100 -o synth.polyphony=512 -o synth.reverb.room-size=0.9 -o synth.reverb.level=0.8 -F m.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 m.mid'.split(),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
mu,_=sf.read('m.wav');mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N]
T=lambda d:np.arange(int(d*R))/R
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=R,output='sos'),x);lpf=lambda x,a,o=2:sosfilt(butter(o,a,'low',fs=R,output='sos'),x);hpf=lambda x,a:sosfilt(butter(2,a,'high',fs=R,output='sos'),x);nz=lambda d:rg.normal(size=int(d*R))
def mkir(d,k,c):
    i=rg.normal(size=(int(d*R),2))*np.exp(-T(d)*k)[:,None];i=np.stack([lpf(i[:,q],c) for q in(0,1)],1);return i/np.sqrt((i**2).sum(0))
room=mkir(.7,9,4200);hallr=mkir(2.6,2.4,3800)
cv=lambda x,ir,k:x+k*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
mu=cv(mu,hallr,.25);fx=np.zeros((N,2));dry=np.zeros((N,2))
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
for k in KN0:add(fx,k,knock(),.75)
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
for q,k in((C[1],.55),(C[12],.45),(C[17],.6),(C[20],1.25),(C[22],1.0)):add(fx,q,boom(),k)
d=C[20]-C[19];add(fx,C[20]-.9,bp(nz(.9),200,5000)*(T(.9)/.9)**3,.5)
# breath behind the peephole in the scare, handle, latch
d=C[21]-C[20];t=T(d);add(fx,C[20],np.tanh(3*bp(nz(d),500,3200))*np.exp(-t*2.2),.35)
t=T(1.1);add(dry,C[21]+.12,bp(nz(1.1),700,3800)*(np.sin(2*np.pi*23*t)>.55)*env(1.1,.1,.1),.30);add(fx,C[21]+1.15,knock(),.5);t=T(.08);add(dry,C[21]+1.12,bp(nz(.08),1500,7000)*np.exp(-t*70),.7)
fx=cv(fx,hallr,.22)+dry
# ---- voices
v=np.zeros((N,2));rms=lambda x:np.sqrt((x**2).mean())
def load(i):a,sr=sf.read(i+'.wav');a=resample_poly(a,147,80);return a/np.sqrt((a[abs(a)>.02]**2).mean())
def lev(a):e=np.sqrt(uniform_filter1d(a**2,int(.012*R))+1e-9);return a*uniform_filter1d(np.where(e>.9,(.9/e)**.55,1),int(.02*R))
def nar(a):a=hpf(a,60);return lev(a+.6*sosfiltfilt(butter(1,[85,190],'band',fs=R,output='sos'),a)+.35*bp(a,2600,6500))
def ph(a):b=bp(a,380,3300,3);b=np.tanh(b*1.8)/1.3;return lev(b*1.45)+bp(rg.normal(size=len(a)),500,3200)*.025
def dr(a):a=np.pad(a,(0,int(.5*R)));b=lpf(a,1150,2)*1.15+.10*bp(a,1500,3600);return lev(b*1.25)
wet={'N':(room,.10),'P':(room,.10),'D':(hallr,.42)}
for i,who,_,_,_ in V:
    a=load(i);j=S[i][0]
    for w in({'B':'PD'}.get(who,who)):
        x={'N':nar,'P':ph,'D':dr}[w](a);q=np.zeros((N,2));add(q,j+(.045 if who=='B' and w=='D' else 0),x,.115*{'N':1,'P':1.0,'D':1.08}[w]*(.78 if who=='B' else 1),{'N':0,'P':(-.12 if who!='B' else -.5),'D':(.10 if who!='B' else .5)}[w]);v+=cv(q,*wet[w])
a_,b_=int(C[8]*R),int(C[18]*R);mu*=.060/rms(mu[a_:b_]);fx*=.050/rms(fx[a_:b_])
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
