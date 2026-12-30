"""W01: one narrator (N), faster than the film. Second person is right here."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
# id, who, caption text, speed, gap after
L=[("h1","N","What happens if you fall through the whole Earth?",1.12,.55),
("a1","N","This hole goes in here, and out the other side.",1.16,.25),
("p1","N","Forget the air. Forget the heat. You just fall.",1.18,.30),
("s1","N","Ten seconds. You're as fast as a racing car.",1.18,.25),
("s2","N","Ten minutes. The rock around you is hotter than lava.",1.18,.30),
("s3","N","Nineteen minutes. You reach the centre of the Earth. Nothing pulls you down. But you're too fast to stop!",1.18,.30),
("s4","N","So you fly out the other side!",1.12,.80),
("t1","N","But nobody catches you. So you fall back in.",1.14,.40),
("t2","N","Back to the start. Then down again. Forever.",1.12,.40),
("q1","N","One friend can grab your hand. Who is it?",1.12,.35)]
o=[]
for i,w,t,s,gp in L:
    a=line(t,6,s*.92,'N',0);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+2.1,1));json.dump(o,open('v.json','w'))
