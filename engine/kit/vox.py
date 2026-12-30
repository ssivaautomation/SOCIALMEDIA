"""Film voices: Supertonic 3 (MIT code, free) + broadcast chain. role: N narrator, M Daniel, P Anna"""
import numpy as np,sys;sys.path.insert(0,'/home/claude/kit/tts')
from st import say
from scipy.signal import butter,sosfiltfilt,resample_poly,fftconvolve
from scipy.ndimage import uniform_filter1d
R=44100;rg=np.random.default_rng(7)
bp=lambda x,a,b,o=1:sosfiltfilt(butter(o,[a,b],'band',fs=R,output='sos'),x);hp=lambda x,a:sosfiltfilt(butter(2,a,'high',fs=R,output='sos'),x)
def comp(a,th,ratio,at=.012):e=np.sqrt(uniform_filter1d(a**2,int(at*R))+1e-9);return a*uniform_filter1d(np.where(e>th,(th/e)**(1-1/ratio),1),int(.02*R))
def norm(a):return a/np.sqrt((a[abs(a)>.02*abs(a).max()]**2).mean())
def chain(a,role):
    a=norm(hp(a,55 if role!='P' else 90))
    if role=='N':a=a+1.0*bp(a,70,160)-.25*bp(a,280,480)+.40*bp(a,2400,4800)+.18*hp(a,8500);d=np.tanh(comp(a,.35,8)*2.6)*.55;a=comp(a,.8,3)+.55*d   # chest + parallel grit = power
    if role=='M':a=a+.45*bp(a,90,190)+.35*bp(a,2500,5000)+.12*hp(a,9000);a=comp(a,.8,3)
    if role=='P':a=a+.25*bp(a,170,320)+.35*bp(a,3000,6000)+.28*hp(a,9000);a=comp(a,.75,3)
    h=bp(a,5500,10000,2);e=np.sqrt(uniform_filter1d(h**2,int(.006*R))+1e-9);a=a-h*np.clip(1-.22/np.maximum(e,.22),0,.7)
    return norm(np.tanh(a*.42)/.42)
def line(text,sid,speed,role,pitch=0,steps=20):
    r=2**(pitch/12);a,sr=say(text,sid,speed/r,steps);a=a if not pitch else np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
    z=np.where(abs(a)>.01*abs(a).max())[0];a=a[max(0,z[0]-400):z[-1]+2500].astype(float);a[-1500:]*=np.linspace(1,0,1500);return chain(a,role)
