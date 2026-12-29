from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np,json,sys
from scipy.signal import resample_poly
k=Kokoro('k.onnx','v.bin');g=k.get_voice_style
# best-graded voices, full-quality model. Narrator is made fast then slowed on tape for real chest depth.
V=dict(N=(.5*g('am_fenrir')+.5*g('am_michael'),.905),P=(.72*g('af_heart')+.28*g('af_bella'),1.0),D=(.72*g('af_heart')+.28*g('af_bella'),.965),B=(.72*g('af_heart')+.28*g('af_bella'),1.0))
# id, who, text, speed, gap after
L=[("h1","P","Don't open the door.",.86,.30),
("h2","P","That's not me.",.80,.95),
("a1","N","Your wife is on the phone. And she's knocking at your door.",1.06,1.15),
("a2","N","It's three oh three in the morning. You're home alone.",1.02,1.25),
("a3","P","Hey, love. I'm stuck at work. I won't be home tonight.",1.02,.35),
("a4","N","You tell her you miss her.",1.0,.30),
("a5","P","I miss you too. Go back to sleep.",.95,1.95),
("a6","D","Honey? I forgot my keys. Can you let me in?",.96,.60),
("a7","N","That's her voice.",.95,.75),
("a7b","N","But the call is still connected.",1.0,.80),
("a8","N","You walk to the door. You look through the peephole.",1.02,.75),
("a9","N","It's her. Same coat. Same hair.",.98,1.0),
("b1","P","Who's there with you?",.88,.65),
("b2","N","You don't answer.",.95,.55),
("b3","P","Listen to me. Whoever that is... don't open the door.",.95,.65),
("b4","D","Honey... who are you talking to?",.86,.90),
("b4b","N","You haven't said a word.",.94,1.15),
("b5","B","Don't trust her.",.84,1.45)]
o=[]
for i,w,t,s,gp in L:
    v,p=V[w];a,sr=k.create(t,voice=v,speed=s/p,lang='en-us');a=resample_poly(a,1000,int(round(1000*p))) if p!=1 else a
    z=np.where(abs(a)>.008)[0];a=a[max(0,z[0]-300):z[-1]+1800];a[-1200:]*=np.linspace(1,0,1200);sf.write(i+'.wav',a,sr);o.append([i,w,t,len(a)/sr,gp]);print(i,w,round(len(a)/sr,2))
print('total',sum(x[3]+x[4] for x in o));json.dump(o,open('v.json','w'))
