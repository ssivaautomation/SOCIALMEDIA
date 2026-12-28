import numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
from scipy.ndimage import uniform_filter1d
from tl import *
R=44100;N=int(R*END);v=np.zeros(N+R);m=np.zeros(N+R);g=np.random.default_rng(1)
def add(b,t,s,k):
    i=max(0,int(t*R));s=s[:len(b)-i];b[i:i+len(s)]+=s*k
for i,_,d in V:
    a,sr=sf.read(i+'.wav');add(v,S[i][2],resample_poly(a,147,80),1)
T=lambda d:np.arange(int(d*R))/R
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=R,output='sos'),x)
def boom(): t=T(2.2);return np.sin(2*np.pi*(34*t+7*(1-np.exp(-t*12))))*np.exp(-t*2.4)+.25*bp(g.normal(size=len(t)),60,500)*np.exp(-t*5)
def wh(d,a=300,b=4000): t=T(d);return bp(g.normal(size=len(t)),a,b)*np.sin(np.pi*t/d)**2
f=lambda n:440*2**((n-69)/12)
def pad(ns,d):
    t=T(d);e=np.minimum(1,t/.8)*np.minimum(1,(d-t)/.8);return sum(np.sin(2*np.pi*f(n)*t+k)+.5*np.sin(2*np.pi*f(n)*1.004*t)+.25*np.sin(4*np.pi*f(n)*t) for k,n in enumerate(ns))*e/len(ns)
A=lambda s:S[s][0]
for a,b,ns in((0,A('s3'),(38,50,57,62,65)),(A('s3'),A('s5'),(34,46,53,58,61)),(A('s5'),A('s7'),(36,48,51,55,60)),(A('s7'),A('s8'),(34,46,53,58,61)),(A('s8'),END+.6,(38,50,57,62,66))):add(m,a-.3,pad(ns,b-a+.7),.17)
# pulse
x=A('s2')
while x<A('s8'):
    t=T(.25);add(m,x,np.sin(2*np.pi*(46*t+4*(1-np.exp(-t*30))))*np.exp(-t*13),.42 if x>A('s3') else .22);
    if x>A('s3'):
        t=T(.05);add(m,x+.25,bp(g.normal(size=len(t)),5000,11000)*np.exp(-t*70),.16)
    x+=.5
STOP=wt('seconds','s1')-1.75
for t,k in((STOP,.9),(wt('ground','s3')+.45,.8),(A('s5')+.1,.5),(wt('starts','s7'),.7),(wt('ripped','s7'),.95)):add(m,t,boom(),k)
add(m,wt("don","s3")-.15,wh(.8),.5);add(m,A('s4')-.4,wh(A('s5')-A('s4')+1.2,200,2500),.42);add(m,A('s5')-.2,wh(5.2,60,900),.95);add(m,A('s6')-.2,wh(4.9,500,5000),.25)
for k in S:
    if k!='s1':add(m,A(k)-.18,wh(.36,800,7000),.22)
for n,d in((74,0),(78,.12),(81,.24)):
    t=T(2);add(m,wt('poles','s8')+d,np.sin(2*np.pi*f(n)*t)*np.exp(-t*2.5),.07)
duck=np.clip(uniform_filter1d(np.abs(v),int(R*.22))*9,0,1);m*=1-.55*duck
v=v/abs(v).max();o=np.tanh((v*.95+m*.62)*1.1)[:N];o[-int(.6*R):]*=np.linspace(1,0,int(.6*R))
sf.write('mix.wav',np.stack([o,o],1)*.9,R)
def ts(t):return f"{int(t//3600):02}:{int(t//60)%60:02}:{int(t%60):02},{int(t%1*1000):03}"
open('what-if-earth-stopped-spinning.srt','w').write('\n'.join(f"{i+1}\n{ts(c[0][0])} --> {ts(c[-1][1])}\n{' '.join(w[2] for w in c)}\n" for i,c in enumerate(CH)))
