from kokoro_onnx import Kokoro
import soundfile as sf, numpy as np, json
k=Kokoro('k.onnx','v.bin')
L=[("s1","What if Earth stopped spinning, for just five seconds?"),
("s2","Right now, the ground at the equator is racing east at more than sixteen hundred kilometres an hour. And so are you."),
("s3","Second one. The ground stops. You don't."),
("s4","Neither does the air. It keeps going, faster than the speed of sound."),
("s5","Second three. The oceans keep moving too, and surge across the land."),
("s6","By second five, you could be more than two kilometres from where you started."),
("s7","Then Earth starts spinning again, and the ground is ripped sideways a second time."),
("s8","The calmest place to be? Near the poles, where the ground barely moves at all."),
("s9","Luckily, nothing we know of could stop a planet that fast. But if it did, where would you be standing?")]
o=[]
for i,t in L:
    a,sr=k.create(t,voice='bm_george',speed=1.08,lang='en-gb')
    z=np.where(abs(a)>.01)[0];a=a[max(0,z[0]-400):z[-1]+1500]
    sf.write(i+'.wav',a,sr);o.append([i,t,len(a)/sr]);print(i,round(len(a)/sr,2))
print(sum(x[2] for x in o),sr);json.dump(o,open('v.json','w'))
