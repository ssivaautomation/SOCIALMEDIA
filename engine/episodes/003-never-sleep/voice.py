from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np,json
k=Kokoro('k.onnx','v.bin');V=.68*k.get_voice_style('am_onyx')+.32*k.get_voice_style('bm_george')
# id, text, speed, silence after, direction
L=[("l1","You will never sleep again.",.9,.45,"cold, certain"),
("l2","And at first, it feels like a gift.",.96,.35,"a small smile"),
("l3","You win back a third of your life. More than twenty extra years, awake.",1.0,.4,"wonder, opening up"),
("l4","Cities never close. Three in the morning looks like three in the afternoon.",1.04,.4,"excited, quick"),
("l5","But your body never powers down. In one small study, a night awake burned about a third more energy than a night asleep.",1.04,.35,"the catch"),
("l6","Now feed eight billion people, who never stop.",1.0,.4,"pressure"),
("l7","And with the lights always on, the stars begin to disappear.",.96,.55,"loss"),
("l8","Then you notice what's missing.",.88,.7,"near whisper"),
("l9","Dreams.",.8,.6,"awe"),
("l10","About two hours of them, every night. Gone.",.93,.7,"sad, then final"),
("l11","And here's the strange part. Evolution had five hundred million years to get rid of sleep.",1.02,.35,"leaning in"),
("l12","It never did. Even jellyfish sleep, and they don't have a brain.",.97,.5,"revelation"),
("l13","We still don't know exactly why.",.93,.5,"honest, quiet"),
("l14","So tonight, close your eyes.",.82,1.5,"warm, slow")]
o=[]
for i,t,s,g,d in L:
    a,sr=k.create(t,voice=V,speed=s,lang='en-gb');z=np.where(abs(a)>.008)[0];a=a[max(0,z[0]-300):z[-1]+1800]
    a[-1200:]*=np.linspace(1,0,1200);sf.write(i+'.wav',a,sr);o.append([i,t,len(a)/sr,g])
json.dump(o,open('v.json','w'));print(sum(x[2]+x[3] for x in o))
