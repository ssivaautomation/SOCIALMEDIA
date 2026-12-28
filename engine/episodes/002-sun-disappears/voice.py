from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np,json
k=Kokoro('k.onnx','v.bin');V=.68*k.get_voice_style('am_onyx')+.32*k.get_voice_style('bm_george')
# id, text, speed, silence after, direction
L=[("l1","The Sun just disappeared.",.93,.3,"shock"),("l2","And you have no idea.",.9,.55,"suspense"),
("l3","For eight minutes, the sky looks perfectly normal. Because its last light is still on the way.",1.0,.55,"mystery"),
("l4","And then...",.82,.75,"dramatic silence"),("l5","Darkness.",.8,.9,"shock"),
("l6","The sky turns black. Seconds later, the Moon goes out too.",.95,.45,"suspense"),
("l7","But look up. Jupiter is still shining. And it won't go dark for over an hour.",.97,.45,"wonder"),
("l8","And Earth? With nothing left to hold it, our planet flies into deep space, at a hundred and seven thousand kilometres an hour.",1.04,.5,"urgency"),
("l9","In about a week, the average place on Earth is as cold as your freezer.",.98,.35,"seriousness"),
("l10","Within a year, it's minus seventy three. And the oceans are sealed under ice.",.97,.7,"seriousness"),
("l11","But deep below, around volcanic vents, the water stays hot. And life... carries on.",.95,.75,"wonder"),
("l12","The Sun is gone.",.85,.4,"powerful conclusion"),("l13","And something down there has no idea.",.87,1.5,"near whisper")]
o=[]
for i,t,s,g,d in L:
    a,sr=k.create(t,voice=V,speed=s,lang='en-gb');z=np.where(abs(a)>.008)[0];a=a[max(0,z[0]-300):z[-1]+1800]
    a[-1200:]*=np.linspace(1,0,1200);sf.write(i+'.wav',a,sr);o.append([i,t,len(a)/sr,g])
json.dump(o,open('v.json','w'));print(sum(x[2]+x[3] for x in o))
