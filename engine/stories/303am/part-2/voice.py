from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np,json,sys
from scipy.signal import resample_poly
k=Kokoro('k.onnx','v.bin');g=k.get_voice_style
# best-graded voices, full-quality model. Narrator is made fast then slowed on tape for real chest depth.
V=dict(N=(.5*g('am_fenrir')+.5*g('am_michael'),.905),P=(.72*g('af_heart')+.28*g('af_bella'),1.0),D=(.72*g('af_heart')+.28*g('af_bella'),.965),B=(.72*g('af_heart')+.28*g('af_bella'),1.0))
# id, who, text, speed, gap after
L=[("h1","P","She's wearing my face.",.84,1.0),
("a1","N","Your wife is on the phone. And she's knocking at your door.",1.06,.45),
("a2","N","Only one of them is real.",.98,.55),
("a3","N","So you ask them both. What did you whisper to me, the night we got married?",1.03,.45),
("a4","N","Nobody else heard it.",.95,1.0),
("a5","P","Love... I could never forget that.",.94,.45),
("a6","D","Honey... I remember every word.",.92,.75),
("a7","N","And then, they both answer.",.98,.60),
("b5","B","I will always come home to you.",.84,.80),
("b6","N","Word for word. At the same time.",.96,.80),
("b7","P","How does she know that?",.90,.55),
("b8","N","You look through the peephole.",1.0,.80),
("c1","D","I will always come home to you.",.86,.40),
("c2","N","That's her voice. But her lips aren't moving.",.96,2.25),
("s1","D","Let me in!",.98,1.05),
("d1","P","Love, listen. Open the door camera. Look at what's really there.",.98,.50)]
o=[]
for i,w,t,s,gp in L:
    v,p=V[w];a,sr=k.create(t,voice=v,speed=s/p,lang='en-us');a=resample_poly(a,1000,int(round(1000*p))) if p!=1 else a
    z=np.where(abs(a)>.008)[0];a=a[max(0,z[0]-300):z[-1]+1800];a[-1200:]*=np.linspace(1,0,1200);sf.write(i+'.wav',a,sr);o.append([i,w,t,len(a)/sr,gp]);print(i,w,round(len(a)/sr,2))
print('total',sum(x[3]+x[4] for x in o));json.dump(o,open('v.json','w'))
