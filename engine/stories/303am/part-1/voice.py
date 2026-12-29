from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np,json
k=Kokoro('k.onnx','v.bin');g=k.get_voice_style
Vn=.68*g('am_onyx')+.32*g('bm_george');Vw=.6*g('bf_emma')+.4*g('af_heart')
# id, who (N narrator, P phone, D door, B both), text, speed, gap after
L=[("a1","N","Your wife is on the phone. She's also knocking on your door.",.98,1.0),
("a2","N","It's three oh three in the morning. You're home alone.",.95,1.7),
("a3","P","Hey, love. I'm stuck at work. I won't be home tonight.",.98,.45),
("a4","N","You tell her you miss her.",.93,.35),
("a5","P","I miss you too. Go back to sleep.",.92,2.2),
("a6","D","Honey? I forgot my keys. Can you let me in?",.95,.75),
("a7","N","That's her voice.",.86,1.0),
("a7b","N","But the call is still connected.",.92,1.1),
("a8","N","You walk to the door. You look through the peephole.",.93,.9),
("a9","N","It's her. Same coat. Same hair.",.88,1.3),
("b1","P","Who's there with you?",.84,.9),
("b2","N","You don't answer.",.86,.6),
("b3","P","Listen to me. Whoever that is... don't open the door.",.90,.9),
("b4","D","Honey... who are you talking to?",.82,1.2),
("b4b","N","You haven't said a word.",.84,1.3),
("b5","B","Don't trust her.",.82,1.6)]
o=[]
for i,w,t,s,gp in L:
    a,sr=k.create(t,voice=Vn if w=='N' else Vw,speed=s,lang='en-gb');z=np.where(abs(a)>.008)[0];a=a[max(0,z[0]-300):z[-1]+1800];a[-1200:]*=np.linspace(1,0,1200);sf.write(i+'.wav',a,sr);o.append([i,w,t,len(a)/sr,gp])
json.dump(o,open('v.json','w'))
