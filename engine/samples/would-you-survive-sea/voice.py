from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np,json
k=Kokoro('k.onnx','v.bin');V=.68*k.get_voice_style('am_onyx')+.32*k.get_voice_style('bm_george')
L=[("l1","You're on this beach. The sea just disappeared.",1.04,.25),("l2","Everyone walks closer. Big mistake.",1.02,.35),
("l3","See that white line? That's the wave. You have minutes.",1.05,.35),("l4","Car, or hill? Choose now!",1.0,2.3),
("l5","The road is jammed. Go up. On foot.",1.10,.8),("l6","You made it.",.92,1.3),
("l7","But look. The sea is leaving again. And the next wave can be bigger.",.97,.9)]
o=[]
for i,t,s,g in L:
    a,sr=k.create(t,voice=V,speed=s,lang='en-gb');z=np.where(abs(a)>.008)[0];a=a[max(0,z[0]-300):z[-1]+1800];a[-1200:]*=np.linspace(1,0,1200);sf.write(i+'.wav',a,sr);o.append([i,t,len(a)/sr,g])
json.dump(o,open('v.json','w'))
