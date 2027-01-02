# W04 sound: trailer music. Synth sub, kicks and braams (made here) + real orchestra (kit/orch.py).
# Only the speech band of the music dips under the voice, so drums and bass stay powerful all the time.
import numpy as np,soundfile as sf,sys
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.ndimage import uniform_filter1d
from tl import *
src=open('r.py').read();i=src.index("s_=lambda k");exec(src[i:src.index("HIT=")])
sys.path.insert(0,'/home/claude/kit');from orch import play,shot
R=44100;N=int(R*(END+1.5));rg=np.random.default_rng(4);n=int(END*R)
T=lambda d:np.arange(int(d*R))/R;nz=lambda d:rg.normal(size=int(d*R))
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=R,output='sos'),x);lpf=lambda x,a,o=2:sosfilt(butter(o,a,'low',fs=R,output='sos'),x);hpf=lambda x,a,o=2:sosfilt(butter(o,a,'high',fs=R,output='sos'),x)
rms=lambda x:np.sqrt((x**2).mean()+1e-12);hz=lambda m:440*2**((m-69)/12)
orc=np.zeros((N,2),np.float32);syn=np.zeros((N,2));drm=np.zeros((N,2));fx=np.zeros((N,2))
def add(b,t,s,k=1,pan=0):
    i=int(float(t)*R)
    if i<0:s=s[-i:];i=0
    s=s[:max(0,N-i)];b[i:i+len(s),0]+=s*k*(1-max(0,pan));b[i:i+len(s),1]+=s*k*(1+min(0,pan))
P=lambda k,m,t,d,v=.6,g=1.,**q:play(orc,k,m,float(t),float(d),v,g,**q)
X=lambda m,t,g=1.,**q:shot(orc,m,float(t),g,**q)
saw=lambda f,d,ph=0:2*((f*T(d)+ph)%1)-1
def sweep(x,f0,f1,parts=24):   # moving low-pass
    o=np.zeros(len(x));L_=len(x)//parts+1;w=np.hanning(2*L_)
    for k in range(-1,parts):
        a=k*L_;f=f0*(f1/f0)**(max(k,0)/parts);lo,hi=max(0,a),min(len(x),a+2*L_)
        if hi-lo<8:continue
        s=max(0,lo-2000);y=lpf(x[s:hi],min(f,18000))[lo-s:];o[lo:hi]+=y*w[lo-a:hi-a]
    return o
_k=(lambda t:np.tanh(2.6*np.sin(2*np.pi*(47*t+7.5*(1-np.exp(-t*30))))*np.exp(-t*6.5))+.35*np.exp(-t*220)*rg.normal(size=len(t)))(T(.45))
_c=(lambda t:bp(rg.normal(size=len(t)),900,7500)*np.exp(-t*15)*.9+np.sin(2*np.pi*(185*t+2*(1-np.exp(-t*40))))*np.exp(-t*18)*.8)(T(.4))
_h=hpf(nz(.06),7500)*np.exp(-T(.06)*70);_kt=[]
def kick(t,g=1.):add(drm,t,_k,g);_kt.append((t,g))
def clap(t,g=1.):add(drm,t,_c,.55*g);X('BDrumNewhit_v7_rr2',t,.6*g)
def boom(d=3.2,f=30,b=95):t=T(d);return np.tanh(2.4*np.sin(2*np.pi*(f*t+(b-f)/7*(1-np.exp(-t*7))))*np.exp(-t*1.3))+.25*lpf(nz(d),500)*np.exp(-t*4)
def braam(t,m,d=1.6,g=1.):
    for pan,dt in((-.7,-.13),(.7,.13),(0,0),(-.3,.07),(.3,-.07)):
        f=hz(m+dt);x=saw(f,d,rg.random())+.8*saw(f*2.003,d,rg.random())+.5*saw(f*3.0,d,rg.random());x=np.tanh(sweep(x,3800,260)*1.7);add(syn,t,x*np.minimum(1,T(d)/.012)*np.exp(-T(d)*1.25),.26*g,pan)
    for i,q in enumerate((m,m+7,m+12)):P('tb',q+12,t,min(d,1.3),1.,1.1*g);P('hn',q+24 if i<2 else q+12,t,min(d,1.3),1.,.9*g)
    P('tu',m+12,t,1.2,1.,1.3*g)
def hit(t,m=38,g=1.):
    kick(t,1.25*g);add(fx,t,boom(),.85*g);braam(t,m-12,1.7,g);X('cymbal-crash1_ff',t,.55*g,d=2.6);X('BDrumNewhit_v7_rr1',t,1.3*g);X('gongHit_f',t,.35*g,d=2.5)
def riser(t,d,g=1.):x=T(d)/d;add(fx,t-d,bp(nz(d),500,9000)*x**2.6,.40*g);f=np.cumsum(180*(6**x))/R;add(fx,t-d,np.sin(2*np.pi*f)*x**2,.16*g);X('susCymb1-cresc-Short',t-.02,.7*g,end=True)
B=60/140;pat=(0,7,12,15,12,7,14,12)
def drive(a,b,chords,lvl=1.,full=True,fill=True):
    """the engine: kick, clap, bass, strings from a to b; chords change every 2 beats"""
    t=a;k=0
    while t<b-.03:
        m=chords[(k//4)%len(chords)];e=k%8
        if e in(0,3,4) or(full and e==6):kick(t,(1. if e in(0,4) else .7)*lvl)
        if e in(2,6) and full:clap(t,lvl)
        add(drm,t,_h,.20*lvl,.3);add(drm,t+B/4,_h,.12*lvl,-.3)
        d=B/2*.92;f=hz(m-12);x=np.tanh((saw(f,d)+saw(f*1.006,d,.3))*1.3);x=lpf(x,300+900*(.5+.5*np.sin(t*2)))+1.1*np.sin(2*np.pi*f*T(d));add(syn,t,x*np.minimum(1,T(d)/.004)*np.minimum(1,(d-T(d))/.02),.50*lvl)
        for q in range(2):
            u=t+q*B/4;P('vcs',m+12+pat[(k*2+q)%8],u,.2,.8,.9*lvl,pan=.2);P('vcs',m+24+pat[(k*2+q+4)%8],u,.18,.8,.55*lvl,pan=-.25)
        if k%4==0:
            P('cbs',m,t,.4,1.,1.5*lvl);[P('hn',m+q,t,2*B,.9,.75*lvl,rel=.15) for q in(24,31)];[P('vn',m+q,t,2*B,.8,.6*lvl,rel=.15) for q in(36,39 if m in(40,41,45,35) else 40)]
        t+=B/2;k+=1
    if fill:
        for q in range(4):X('BDrumNewhit_v7_rr2',b-(4-q)*B/4,.6+.15*q)
E_,D_,Cn,G_,A_,B_,F_=40,38,36,43,45,35,41
# HOOK: thunder and full orchestra on frame one
def thunder(t,g=1.,d=2.6):
    x=nz(.10)*np.exp(-T(.10)*35);add(fx,t,hpf(x,1200),3.2*g);r=lpf(nz(d),420)*np.exp(-T(d)*1.5)*(.6+.4*np.sin(T(d)*23+3*np.sin(T(d)*7)));add(fx,t+.03,r,4.2*g,rg.uniform(-.3,.3));add(fx,t,boom(d,28,150),1.1*g)
def zap(t,d,g=1.):x=T(d);s=bp(nz(d),1800,7000)*(rg.random(len(x))>.985).astype(float);s=fftconvolve(s,np.exp(-T(.004)*900))[:len(x)];add(fx,t,(s*3+.25*np.sign(np.sin(2*np.pi*100*x))*bp(nz(d),900,4000))*np.minimum(1,(d-x)*8),g)
hit(0,E_,1.2);thunder(0,1.2);drive(B/2,C1,(E_,),1.,True,False);hit(C1,G_,1.);drive(C1+B/2,C2-.05,(G_,D_),1.05)
hit(C2,E_,1.);thunder(C2+.25,.6);drive(C2+B/2,CU,(E_,),.9,True,False);drive(CU,CT,(Cn,D_),1.05,True,False);zap(CU,CT-CU,.9);riser(CT,.6,.8);hit(CT,E_,1.1);thunder(CT,.5);drive(CT+B/2,C3,(E_,),1.,True,False);hit(C3,Cn,1.1);drive(C3+B/2,C4-.1,(Cn,D_),1.,True,True)
kick(C4,1.2);P('cbs',E_,C4,.9,1.,1.6);riser(CF,min(.5,CF-C4),1.2);hit(CF,E_,1.25);thunder(CF,.7);drive(CF+B/2,C5,(E_,),1.05,True,False);hit(C5,G_,1.15);thunder(C5,.9);drive(C5+B/2,C6-.05,(G_,D_),1.15)
kick(C6,1.2);riser(CH_,min(.5,CH_-C6),1.2);hit(CH_,F_,1.25);zap(CH_,.9,1.);thunder(CH_,.5);drive(CH_+B/2,C7,(F_,),1.1,True,False);hit(C7,F_+1,1.1);drive(C7+B/2,C8-.1,(F_+1,E_,F_),1.15);riser(C8,.8,1.)
kick(C8,1.3);riser(CB,min(.5,CB-C8),1.2);hit(CB,E_-2,1.5);thunder(CB,1.5,3.2);add(fx,CB,boom(3.,25,160),1.4);drive(CB+B,C9,(E_,),1.05,True,False);hit(C9,F_,.8);drive(C9+B/2,C10-.05,(F_,E_),1.05);riser(C10,.6,1.)
hit(C10,G_,1.2);zap(C10,C11-C10-.2,.55)                         # protected: big bright chord
for m in(67,71,74,79):P('hn',m,C10,C11-C10-.2,1.,.6);P('vn',m+12,C10,C11-C10-.2,.9,.45)
drive(C10+B/2,C11-.1,(G_,D_),1.1);riser(C11,.6,1.1)
hit(C11,E_,1.35);drive(C11+B,C12,(E_,),1.,True,False);hit(C12,Cn,1.15);zap(C12,.8,.9);riser(C12+.7,.5,.9);hit(C12+.7,D_,1.);thunder(C12+.7,.9);drive(C12+.7+B/2,C13,(D_,),1.15,True,False);hit(C13,A_,1.1);drive(C13+B/2,C14-.1,(A_,Cn,D_),1.15);thunder(C13+.95,.6)
hit(C14,G_,1.25);drive(C14+B/2,C15-.05,(G_,D_),1.1);riser(C15,.6,1.)
for m in(67,71,74):P('hn',m,C14,C15-C14-.1,1.,.6)
hit(C15,E_,1.2);thunder(C15,.5);drive(C15+B/2,C16,(E_,Cn),1.05);hit(C16,D_,.9);drive(C16+B/2,CA,(D_,),1.1,True,False);kick(CA,1.3);drive(CA,C17,(B_,),1.15);riser(C17,.5,1.)
hit(C17,E_,1.3);drive(C17+B/2,END-.45,(E_,Cn),1.15,True,False)
def whoosh(at,d,k,up):x=T(d)/d;add(fx,at-(d if up else 0),bp(nz(d),250,4500)*(x**2.5 if up else (1-x)**2),k)
for q in(C1,C2,C3,C5,C7,C9,C12,C13,C14,C16):whoosh(q,.3,.35,1)
def rainy(a,b,k):x=T(b-a);add(fx,a,bp(nz(b-a)[:len(x)],900,6000)*np.minimum(1,x*6)*np.minimum(1,(b-a-x)*6),k)
for a_,b_ in((0,C1),(C5,C6),(C8,C9),(C11,C13)):rainy(a_,b_,.22)
# ---- mix the music
ir=rg.normal(size=(int(1.6*R),2))*np.exp(-T(1.6)*3.6)[:,None];ir=np.stack([bp(ir[:,q],200,5000) for q in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
orc=orc.astype(float);orc=orc+.28*np.stack([fftconvolve(orc[:,q],ir[:,q])[:N] for q in(0,1)],1)
sc=np.ones(N)                                              # side-chain: bass and strings breathe with the kick
for t,g in _kt:i=int(t*R);d=T(.20);s=1-.55*g*np.exp(-d*16);sc[i:i+len(s)]=np.minimum(sc[i:i+len(s)],s[:max(0,N-i)])
L=lambda b,k:b*(k/rms(b[:n]));mu=(L(orc,.085)+L(syn,.105))*np.clip(sc,.3,1)[:,None]+L(drm,.105);fx=L(fx,.060)
mu=np.tanh((mu+fx)*1.7)/1.7                                # glue and loudness
# ---- voice
v=np.zeros((N,2));A=np.zeros(N)
def lev(a):e=np.sqrt(uniform_filter1d(a**2,int(.012*R))+1e-9);return a*uniform_filter1d(np.where(e>.9,(.9/e)**.6,1),int(.02*R))
for i,*_ in V:
    a,_s=sf.read(i+'.wav');a=lev(a/np.sqrt((a[abs(a)>.02]**2).mean()));add(v,S[i][0],a+.35*bp(a,1800,5200),.165);A[int(S[i][0]*R)-int(.05*R):int(S[i][1]*R)+int(.04*R)]=1
A=uniform_filter1d(A,int(.09*R));sb=butter(2,[260,5500],'band',fs=R,output='sos');mid=lambda x:sosfiltfilt(sb,x,axis=0)
M_=mid(mu);rest=mu-M_;g=np.ones(N);cut=np.zeros(N)
for i,(a,b) in S.items():
    x,y=int(a*R),int(b*R);r=20*np.log10(rms(mid(v[x:y]))/rms(M_[x:y]));cut[max(0,x-int(.05*R)):y+int(.04*R)]=min(0,r-9.5);print(i,'speech band before',round(r,1),end=' | ')
G=10**(uniform_filter1d(cut,int(.09*R))/20);bed=M_*G[:,None]+rest*(1-.42*A)[:,None]
print()
for i,(a,b) in S.items():
    x,y=int(a*R),int(b*R);print(i,'speech',round(20*np.log10(rms(mid(v[x:y]))/rms(mid(bed[x:y]))),1),'all',round(20*np.log10(rms(v[x:y])/rms(bed[x:y])),1),end=' | ')
fo=np.ones(n);fo[-int(.3*R):]=np.linspace(1,0,int(.3*R));m=np.tanh((v+bed)[:n]*1.25)*fo[:,None];sf.write('mix.wav',m*.8,R);sf.write('music.wav',bed[:n]*.9,R)
print('\nper second dB',[round(20*np.log10(rms(m[k*R:(k+1)*R]))) for k in range(int(END))])
ts=lambda t:f"{int(t//3600):02}:{int(t//60)%60:02}:{int(t%60):02},{int(t%1*1000):03}"
open('subs.srt','w').write('\n'.join(f"{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n{' '.join(w[2] for w in c)}\n" for i,c in enumerate(CH)))
