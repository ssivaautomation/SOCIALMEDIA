import numpy as np,soundfile as sf,mido,subprocess,sys
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,sosfiltfilt
from scipy.ndimage import uniform_filter1d
from tl import *
sys.argv=['x','none'];src=open('r.py').read();ns=dict(S=S,END=END,wt=wt);i=src.index('B0=4.52');exec(src[i:src.index('def frame')],ns);g=lambda k:ns[k]
B0,BLK,N0,MO,J0,J1,E0,E1,F0,G0,G1,H0,I0,K0,CUT=[g(k) for k in 'B0 BLK N0 MO J0 J1 E0 E1 F0 G0 G1 H0 I0 K0 CUT'.split()]
R=44100;N=int(R*(END+1));rg=np.random.default_rng(2)
# ---- orchestra
ev=[];CHN={}
def note(p,n,t,d,v,cc=None):
    ch=CHN.setdefault(p,[x for x in range(16) if x!=9][len(CHN)]);ev.append((t,1,ch,n,v));ev.append((t+d,0,ch,n,0))
def swell(p,t0,t1,a,b):
    ch=CHN.setdefault(p,[x for x in range(16) if x!=9][len(CHN)])
    for k in range(25):ev.append((t0+(t1-t0)*k/24,2,ch,11,int(a+(b-a)*k/24)))
def chord(p,ns_,t,d,v):[note(p,n,t,d,v) for n in ns_]
STR,SLO,CHO,BRA,HRN,TBN,TIM,TAI,PNO,CBS,TRM,HRP=48,49,52,61,60,57,47,116,0,43,44,46
# opening: rising cluster into the vanish
swell(TRM,0,1.8,70,127);chord(TRM,(50,53,57,62,65,68),0,1.8,100);swell(BRA,0,1.8,50,127);chord(BRA,(38,45,50),0,1.8,95);note(TIM,38,0,1,120);note(TAI,45,0,1,120)
for k in range(9):note(TIM,38,.8+k*.115,.2,60+k*7)
note(TAI,40,1.84,2,127);note(TBN,26,1.84,2.2,127);note(TBN,38,1.84,2.2,120);swell(SLO,2.2,4.5,40,85);chord(SLO,(38,50,57),2.2,2.3,70)
# eight minutes: piano + ticking ostinato growing
for k,n in enumerate((74,77,81,76,74,77,82,81,74)):note(PNO,n,B0+.1+k*.75,2.2,58+k*3)
x=B0;k=0
while x<BLK-.1:
    f=(x-B0)/(BLK-B0);note(CBS,38 if k%8<6 else 41,x,.16,int(50+55*f));note(STR,(50,57,53,57)[k%4],x,.14,int(35+60*f));x+=.25;k+=1
swell(SLO,B0,BLK,30,120);chord(SLO,(50,57,62,65),B0,BLK-B0-3,65);chord(SLO,(46,58,62,65),BLK-3,2.95,85);swell(TRM,BLK-2.2,BLK,20,127);chord(TRM,(69,74,77,80),BLK-2.2,2.15,95)
# dark sky
swell(TRM,N0,MO,25,70);chord(TRM,(74,77,81),N0,MO-N0,55);swell(CHO,N0,J0,30,90);chord(CHO,(50,57,65),N0,J0-N0-.4,70);chord(SLO,(38,45),N0,J0-N0,70);note(PNO,81,N0+.2,2,55);note(PNO,77,N0+1.6,2,52);note(PNO,26,MO,4,100);note(TIM,33,MO,2,95)
# Jupiter: wonder
swell(STR,J0,J1+1,60,115);chord(STR,(46,58,62,65,70),J0,2.35,85);chord(STR,(41,57,60,65,72),J0+2.35,E0-J0-2.3,92);swell(CHO,J0,E0,60,115);chord(CHO,(58,65,70),J0,2.35,85);chord(CHO,(57,65,72),J0+2.35,2.4,90)
for k,n in enumerate((58,62,65,70,74,77,82,86,82,77,74,70,57,60,65,69,72,77,81,84,81,77,72)):note(HRP,n,J0+k*.196,1,66)
chord(HRN,(58,65),J0+.1,2.2,75);chord(HRN,(57,65,69),J0+2.4,2.2,80)
# flight: drive
x=E0;k=0;roots=(38,38,34,34,41,41,36,36)
while x<F0-.12:
    f=(x-E0)/(F0-E0);r=roots[min(7,int(f*8))];note(CBS,r,x,.15,int(75+50*f));note(STR,(r+12,r+19,r+15 if r in(38,) else r+16,r+19)[k%4]+12*(k%2),x,.13,int(60+55*f))
    if k%4==0 or(f>.35 and k%4==3):note(TAI,40+(k%8==0)*-3,x,.6,int(75+50*f))
    if f>.7:note(TIM,38,x,.2,int(60+60*f))
    x+=.25 if f<.75 else .125*1.0;k+=1
for j,(a,b,ns_) in enumerate(((E0+1.4,E1,(50,57,62)),(E1,E1+1.7,(46,53,58,65)),(E1+1.7,E1+3.2,(41,53,60,65)),(E1+3.2,F0,(48,55,60,67)))):chord(BRA,ns_,a,b-a,80+j*13);chord(HRN,ns_,a,b-a,75+j*13)
swell(BRA,E0+1.4,F0,45,127);swell(HRN,E0+1.4,F0,50,127);swell(CHO,E1,F0,60,127);chord(CHO,(62,65,70),E1,1.7,95);chord(CHO,(60,65,72),E1+1.7,1.5,100);chord(CHO,(64,67,72),E1+3.2,F0-E1-3.2,110)
note(TAI,36,F0,2,127);note(TBN,26,F0,2.6,120);note(TIM,38,F0,2,120)
# freeze
swell(SLO,F0+.3,G1,75,45);chord(SLO,(50,57,65,69),F0+.3,G0-F0-.4,68);chord(SLO,(46,58,62,69),G0,G1-G0,68);swell(TRM,F0+.5,G1,30,60);chord(TRM,(81,86),F0+.5,G1-F0-.6,50)
for k,n in enumerate((81,77,76,74,72,70,69,65,62,57)):note(PNO,n,F0+.5+k*.78,2.4,64-k)
chord(BRA,(26,38,45),G1,1.5,105);note(TAI,36,G1,2,120);chord(CHO,(50,57,62),G1,1.6,80)
# the deep: swell to climax
C1=wt('life','l11');swell(SLO,H0,C1,35,120);chord(SLO,(38,50,57),H0,C1-H0,75);swell(CHO,H0+1,C1,25,110);chord(CHO,(62,66,69),H0+1.4,C1-H0-1.4,75)
for k in range(12):note(HRP,(50,57,62,66,69,74)[k%6]+(12 if k>5 else 0),H0+1.4+k*.2,1.4,55+k*2)
for k in range(8):note(TIM,45,C1-.96+k*.12,.2,50+k*9)
for p,v in((STR,112),(BRA,100),(CHO,112),(HRN,108)):swell(p,C1,I0,112,127);chord(p,(50,57,62,66,69,74) if p!=BRA else (38,50,57,62),C1,I0-C1-.05,v)
note(TAI,38,C1,2,127);note(TIM,38,C1,2,120);note(TBN,38,C1,1.7,110);note(PNO,26,C1,3,110)
# ending: piano alone, hush
swell(SLO,I0+.1,END-1,70,30);chord(SLO,(43,50,58),I0+.1,2.1,52);chord(SLO,(38,50,57,62),K0,2.7,50)
for n,tt in((74,I0+.2),(70,I0+.9),(69,I0+1.55),(65,K0+.1),(64,K0+.9),(62,K0+1.7)):note(PNO,n,tt,2.6,66)
note(PNO,26,END-1.55,1.4,92);note(TIM,26,END-1.55,1.2,70)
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
# sub layer following the drama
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
add(fx,0,bp(nz(1.85),40,700)*(.35+.65*sw(1.85)),1.1);add(fx,0,bp(nz(1.8),900,5000)*sw(1.8,3),.22);add(fx,1.84,boom(3.4,27,95),.95);add(fx,0,boom(1.6,34,80),.55)
add(fx,B0,lp_(bp(nz(BLK-B0),180,1600),1100)*env(BLK-B0,.8,.02)*(.6+.4*np.sin(2*np.pi*.23*T(BLK-B0))),.13)
x=B0+.2
while x<BLK-.05:
    f=(x-B0)/(BLK-B0);t=T(.05);add(fx,x,bp(nz(.05),2200,6000)*np.exp(-t*120),.35+.5*f,.3 if int(x*2)%2 else -.3);x+=.5 if f<.6 else .25
t=T(1.5);add(fx,BLK,np.sin(2*np.pi*(120*np.exp(-t*2.6)/-2.6*-1*1)*1)*0+np.sin(2*np.pi*np.cumsum(28+150*np.exp(-t*5))/R)*np.exp(-t*2),.8)
hb=lambda:(lambda t:np.sin(2*np.pi*(44*t+3*(1-np.exp(-t*25))))*np.exp(-t*14))(T(.4))
for q in(BLK+.75,BLK+1.75,N0-.5+.35):add(fx,q,hb(),.75);add(fx,q+.24,hb(),.5)
add(fx,N0,bp(nz(J0-N0),120,700)*env(J0-N0,1,.6)*(.6+.4*np.sin(2*np.pi*.31*T(J0-N0))),.12);add(fx,MO-.7,whoosh(.75,100,2500),.35);add(fx,MO+.02,boom(2,28,60),.55)
add(fx,J0-.3,whoosh(1.1,200,3000),.22)
add(fx,E1-.6,whoosh(1.0,150,6000),.55);d=F0-E1;add(fx,E1,bp(nz(d),45,420)*env(d,.4,.1)*(.55+.45*T(d)/d),.75);add(fx,E1,boom(2.6,28,85),.7);add(fx,F0,boom(3,26,80),.75);add(fx,F0-1.2,whoosh(1.25,400,8000),.35)
d=H0-F0;t=T(d);w=bp(nz(d),260,1500);w2=bp(nz(d),700,2600);add(fx,F0,w*env(d,1,.3)*(.5+.35*np.sin(2*np.pi*.17*t)+.15*np.sin(2*np.pi*.41*t+1)),.20,-.2);add(fx,F0,w2*env(d,1,.3)*(.5+.5*np.sin(2*np.pi*.23*t+2)),.07,.3)
for q,k in((F0+2.9,.3),(G0+.6,.35),(G0+1.7,.3),(G1+.05,.8),(G1+.35,.5),(G1+.62,.4)):
    t=T(.5);add(fx,q,(bp(nz(.5),700,7000)*np.exp(-t*30)+.8*bp(nz(.5),120,900)*np.exp(-t*12)+.4*np.sin(2*np.pi*(2400*np.exp(-t*20)/-20))*np.exp(-t*14)),k,rg.uniform(-.5,.5))
add(fx,G1,boom(2,30,70),.5)
d=I0-H0;add(fx,H0,lp_(nz(d),260)*env(d,.25,.1),.75);add(fx,H0-.15,lp_(nz(.8),900)*np.exp(-T(.8)*5),1.0)
for k in range(46):
    t=T(.09);f=rg.uniform(380,1100);add(fx,H0+.1+rg.uniform(0,d-.3),np.sin(2*np.pi*(f*t+f*3*t*t))*np.sin(np.pi*t/.09)**2,rg.uniform(.02,.07),rg.uniform(-.7,.7))
add(fx,C1,boom(2.8,32,80),.55);add(fx,I0-.02,whoosh(.7,80,900),.3)
d=END-K0;add(fx,K0,lp_(nz(d),240)*env(d,.4,1),.55);add(fx,END-1.55,boom(1.5,28,55),.6)
for c in CUT:
    if c not in(BLK,):add(fx,c-.14,whoosh(.3,600,6000),.10)
fx=rev(fx,.22)
# hard silence at the blackout
def gate(b,k):
    a,z=int(BLK*R),int(N0*R);e=np.ones(N);n=int(.05*R);e[a:a+n]=np.linspace(1,k,n);e[a+n:z-n*4]=k;e[z-n*4:z]=np.linspace(k,1,n*4);return b*e[:,None]
mu=gate(mu,.03)
# ---- narration chain
v=np.zeros(N)
for i,_,_,_ in V:
    a,sr=sf.read(i+'.wav');a=resample_poly(a,147,80);a/=np.sqrt((a[abs(a)>.02]**2).mean());k=.12*{'l13':.86,'l5':1.05,'l1':1.1}.get(i,1);j=int(S[i][0]*R);v[j:j+len(a)]+=a*k
v=sosfilt(butter(2,62,'high',fs=R,output='sos'),v);v=v+.55*sosfiltfilt(butter(1,[85,190],'band',fs=R,output='sos'),v)+.30*bp(v,2600,6500)
e=np.sqrt(uniform_filter1d(v**2,int(.012*R))+1e-9);thr=.11;gn=np.where(e>thr,(thr/e)**.55,1);v=v*uniform_filter1d(gn,int(.02*R));v=np.tanh(v*1.9)/1.9
vs=np.stack([v,v],1);wet=np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1);late=np.ones(N)*.075;late[int(S['l12'][0]*R):]=.15;late[int(S['l5'][0]*R):int(S['l6'][0]*R)]=.24;vs=vs+wet*late[:,None]
# levels + ducking
rms=lambda x:np.sqrt((x**2).mean());mu*=.085/rms(mu[int(E1*R):int(F0*R)]);fx*=.050/rms(fx[int(E1*R):int(F0*R)])
act=np.clip(uniform_filter1d(abs(v),int(.10*R))*26,0,1);act=uniform_filter1d(act,int(.22*R));mu*=(1-.60*act)[:,None];fx*=(1-.45*act)[:,None]
eg=np.zeros(N)
for i,db in dict(l1=-5.5,l3=5,l4=2,l8=-3.2,l11=-2.2,l12=3,l13=1.5).items():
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
