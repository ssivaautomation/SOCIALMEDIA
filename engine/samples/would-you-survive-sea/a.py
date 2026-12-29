import numpy as np,soundfile as sf,mido,subprocess,sys
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve,sosfiltfilt
from scipy.ndimage import uniform_filter1d
from tl import *
src=open('r.py').read();ns=dict(S=S,END=END,wt=wt);i=src.index("T1=S['l2']");exec(src[i:src.index('CARS=')],ns)
T1,T2,T3,T4,T5,T6,T7,M1,M2,A7,B7,CUT=[float(ns[k]) if k!='CUT' else ns[k] for k in 'T1 T2 T3 T4 T5 T6 T7 M1 M2 A7 B7 CUT'.split()]
R=44100;N=int(R*(END+1));rg=np.random.default_rng(2);ev=[];CHN={}
def cho(p):return CHN.setdefault(p,[x for x in range(16) if x!=9][len(CHN)])
def note(p,n,t,d,v):ev.append((t,1,cho(p),n,v));ev.append((t+d,0,cho(p),n,0))
def swell(p,t0,t1,a,b):
    for k in range(25):ev.append((t0+(t1-t0)*k/24,2,cho(p),11,int(a+(b-a)*k/24)))
def chord(p,nn,t,d,v):[note(p,n,t,d,v) for n in nn]
STR,SLO,CHO,BRA,TIM,TAI,PNO,CBS,TRM=48,49,52,61,47,116,0,43,44
dis=wt('disappeared','l1')
swell(SLO,0,dis,70,120);chord(SLO,(50,57,62),0,dis,80);swell(TRM,0,dis,30,127);chord(TRM,(69,74,75),0,dis,95);note(TAI,38,dis,2,127);note(TIM,33,dis,2,120);chord(BRA,(33,45),dis,1.0,105)
# unease
swell(SLO,dis,T2,45,95);chord(SLO,(33,45,52),dis+.1,T2-dis-.1,75);chord(TRM,(75,76),T1,T2-T1,55);note(PNO,81,T1+.2,2,62);note(PNO,82,T1+1.2,2,62);note(PNO,29,wt('mistake','l2'),2.5,115);note(TAI,36,wt('mistake','l2'),1.5,115)
# wave builds, choice drives
x=T2;k=0
while x<T6-.1:
    f=(x-T2)/(T6-T2);r=33 if k%16<8 else 34
    note(CBS,r,x,.11,int(72+50*f));note(STR,(r+24,r+24,r+27,r+24,r+30,r+24,r+27,r+25)[k%8],x,.10,int(58+60*f))
    if k%8 in(0,3,6):note(TAI,40 if k%8 else 36,x,.5,int(75+48*f))
    if x>T4 and k%2==0:note(TIM,33+(k%4)*2,x,.15,int(75+35*f))
    x+=.125;k+=1
swell(BRA,T2,T3,40,127);chord(BRA,(33,40,45),T2+.1,M2-T2-.1,85);chord(BRA,(34,41,46,53),M2,T3-M2,115);swell(CHO,M1,T3,40,120);chord(CHO,(57,58,64),M1,T3-M1,95)
swell(TRM,T3,T4,30,127);chord(TRM,(76,77,82),T3,T4-T3,90);note(TAI,33,T3,1.5,127)
swell(BRA,T4,T6,70,127);chord(BRA,(33,45,52),T4,T5-T4,105);chord(BRA,(38,45,53,57),T5,T6-T5,118);swell(CHO,T5,T6,60,127);chord(CHO,(62,65,69),T5,T6-T5,100)
# release
note(TAI,33,T6,2,127);note(TIM,38,T6,2,125);swell(STR,T6,T7,120,80);chord(STR,(50,57,62,66,69),T6,T7-T6+.2,95);swell(CHO,T6,T7,120,60);chord(CHO,(62,66,69),T6,T7-T6,85)
# dread returns
chord(SLO,(33,45),T7+.2,END-T7-.3,85);note(PNO,81,T7+.3,2,70);note(PNO,82,T7+1.2,2,70);swell(TRM,A7,END-.25,20,127);chord(TRM,(75,76,81),A7,END-A7-.3,95);swell(BRA,B7,END-.25,40,127);chord(BRA,(33,40,45,46),B7,END-B7-.28,112);note(TAI,33,B7,1.5,125)
m=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=1000000))
for p,ch in CHN.items():tr.append(mido.Message('program_change',channel=ch,program=p));tr.append(mido.Message('control_change',channel=ch,control=91,value=60))
last=0
for t,k,ch,a,b in sorted(ev,key=lambda e:(e[0],e[1])):
    tk=int(max(t,0)*480);d=tk-last;last=tk;tr.append(mido.Message('control_change',channel=ch,control=a,value=max(0,min(127,b)),time=d) if k==2 else mido.Message('note_on' if k else 'note_off',channel=ch,note=a,velocity=max(1,min(127,b)) if k else 0,time=d))
m.save('m.mid');subprocess.run('fluidsynth -ni -g 0.5 -r 44100 -o synth.polyphony=512 -o synth.reverb.room-size=0.8 -o synth.reverb.level=0.6 -F m.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 m.mid'.split(),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
mu,_=sf.read('m.wav');mu=np.pad(mu,((0,max(0,N-len(mu))),(0,0)))[:N]
T=lambda d:np.arange(int(d*R))/R
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x);lpf=lambda x,a:sosfilt(butter(2,a,'low',fs=R,output='sos'),x);nz=lambda d:rg.normal(size=int(d*R))
ir=rg.normal(size=(int(2*R),2))*np.exp(-T(2)*3.2)[:,None];ir=np.stack([lpf(ir[:,k],5200) for k in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));rev=lambda x,k:x+k*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)
mu=rev(mu,.2);fx=np.zeros((N,2))
def add(t,s,k=1,pan=0):
    i=int(t*R)
    if i<0:s=s[-i:];i=0
    s=s[:max(0,N-i)];fx[i:i+len(s),0]+=s*k*(1-max(0,pan));fx[i:i+len(s),1]+=s*k*(1+min(0,pan))
env=lambda d,a,r:np.minimum(1,T(d)/a)*np.minimum(1,(d-T(d))/r)
def boom(d=2.5,f=30,b=80):t=T(d);return np.tanh(1.6*np.sin(2*np.pi*(f*t+(b-f)/9*(1-np.exp(-t*9))))*np.exp(-t*1.9))+.35*lpf(nz(d),420)*np.exp(-t*4)
def whoosh(d,a=300,b=5000):t=T(d);return bp(nz(d),a,b)*np.sin(np.pi*(t/d)**1.4)**2
hb=lambda:(lambda t:np.sin(2*np.pi*(46*t+3*(1-np.exp(-t*25))))*np.exp(-t*14))(T(.4))
# sea sucking away, then eerie quiet
d=T1+.4;t=T(d);add(0,bp(nz(d),300,4200)*np.exp(-t*1.1)*env(d,.05,.4),.75);add(.2,bp(nz(2.2),150,900)*(T(2.2)/2.2)*env(2.2,.3,.25),.5);add(dis,boom(),.6)
for q in(.15,1.3,3.4,5.0):  # gulls
    t=T(.38);f=1500+500*np.sin(2*np.pi*3.4*t+.4)-700*t;add(q,np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/R))*np.sin(np.pi*t/.38)**1.5,.045,rg.uniform(-.7,.7))
for q in np.arange(T1+.1,T2-.1,.19):t=T(.05);add(q+rg.uniform(0,.05),bp(nz(.05),900,4200)*np.exp(-t*90),.22,rg.uniform(-.5,.5))
# roar grows
d=T6-T2;g=(T(d)/d);add(T2,(bp(nz(d),38,240)*1.0+.35*bp(nz(d),240,1400))*(.12+.88*g**1.5)*env(d,.2,.05),1.0)
x=T1;k=0
while x<T6:
    f=(x-T1)/(T6-T1);add(x,hb(),.3+.5*f);add(x+.2,hb(),.2+.35*f);x+=1.0-.48*f
# clock ticks in the choice
t0=wt('choose','l4')-.05;R0=(T4-t0)/3
for j in range(3):
    t=T(.35);add(t0+j*R0,np.sin(2*np.pi*(880 if j<2 else 1320)*t)*np.exp(-t*13)+.5*bp(nz(.35),2000,7000)*np.exp(-t*60),.42)
x=T3
while x<T4-.05:t=T(.04);add(x,bp(nz(.04),2500,6500)*np.exp(-t*130),.5,.3 if k%2 else -.3);k+=1;x+=.25
# horns in the jam
for q,f1,dd in((T4+.08,392,.42),(T4+.55,330,.30),(T4+.9,440,.5),(T4+1.15,370,.35)):
    t=T(dd);add(q,sum(np.tanh(3*np.sin(2*np.pi*f1*r*t)) for r in(1,1.26))*env(dd,.015,.05),.075,rg.uniform(-.6,.6))
for q in np.arange(T5,T6-.1,.29):t=T(.12);add(q,bp(nz(.12),180,1900)*np.exp(-t*38),.5,.2*(-1)**int(q*10));
for q in np.arange(T5+.05,T6-.2,.62):add(q,bp(nz(.34),500,2600)*np.sin(np.pi*T(.34)/.34)**2,.16)
d=T7-T6+.6;t=T(d);add(T6,boom(3,26,85),.95);add(T6,bp(nz(d),60,2600)*np.exp(-t*.7)*env(d,.02,.5),.8)
d=2.2;add(A7,bp(nz(d),250,3000)*(T(d)/d)*env(d,.3,.2),.32);add(B7,boom(2,28,75),.8);d=END-B7;add(B7,bp(nz(d),38,300)*(T(d)/d)*env(d,.1,.05),1.0)
for c in CUT:add(c-.12,whoosh(.26,600,6500),.13)
fx=rev(fx,.15)
v=np.zeros(N)
for i,_,_,_ in V:
    a,sr=sf.read(i+'.wav');a=resample_poly(a,147,80);a/=np.sqrt((a[abs(a)>.02]**2).mean());j=int(S[i][0]*R);v[j:j+len(a)]+=a*.125
v=sosfilt(butter(2,62,'high',fs=R,output='sos'),v);v=v+.5*sosfiltfilt(butter(1,[85,190],'band',fs=R,output='sos'),v)+.42*bp(v,2600,6500);e=np.sqrt(uniform_filter1d(v**2,int(.012*R))+1e-9);v=v*uniform_filter1d(np.where(e>.11,(.11/e)**.55,1),int(.02*R));v=np.tanh(v*1.9)/1.9
vs=np.stack([v,v],1)+.06*np.stack([fftconvolve(v,ir[:,c])[:N] for c in(0,1)],1)
rms=lambda x:np.sqrt((x**2).mean());a_,b_=int(T2*R),int(T6*R);mu*=.080/rms(mu[a_:b_]);fx*=.058/rms(fx[a_:b_])
act=uniform_filter1d(np.clip(uniform_filter1d(abs(v),int(.10*R))*26,0,1),int(.18*R));mu*=(1-.62*act)[:,None];fx*=(1-.55*act)[:,None]
n=int(END*R)
for _ in range(3):   # keep every line clearly above the bed
    bed=mu+fx;eg=np.zeros(N)
    for i,(a,b) in S.items():
        x,y=int(a*R),int(b*R);r=20*np.log10(rms(vs[x:y])/rms(bed[x:y]))
        if r<8.5:eg[max(0,x-int(.08*R)):y+int(.05*R)]=r-8.5
        print(i,round(r,1),end=' ')
    print();g=10**(uniform_filter1d(eg,int(.2*R))/20);mu*=g[:,None];fx*=g[:,None]
fo=np.ones(n);fo[-int(.12*R):]=np.linspace(1,0,int(.12*R))
for nm,b in(('narration',vs),('music',mu),('effects',fx)):sf.write(f'stem_{nm}.wav',b[:n]*fo[:,None]*.9,R)
sf.write('mix.wav',np.tanh((vs+mu+fx)[:n]*1.1)*fo[:,None],R)
ts=lambda t:f"{int(t//3600):02}:{int(t//60)%60:02}:{int(t%60):02},{int(t%1*1000):03}"
open('subs.srt','w').write('\n'.join(f"{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n{' '.join(w[2] for w in c)}\n" for i,c in enumerate(CH)))
