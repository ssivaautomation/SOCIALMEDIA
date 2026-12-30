"""W01: one narrator (N), faster than the film. Second person is right here."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
# id, who, caption text, speed, gap after
L=[("h1","N","This hole has no bottom.",1.08,.12),
("a1","N","It goes through the whole Earth. And you just fell in.",1.14,.18),
("p1","N","Imagine there's no air, and nothing can burn you.",1.14,.30),
("s1","N","Ten seconds. You're as fast as a racing car.",1.12,.25),
("s2","N","Ten minutes. The rock is hotter than lava.",1.12,.25),
("s3","N","Nineteen minutes. The centre. Zero gravity. But you can't stop.",1.12,.25),
("s4","N","Thirty eight minutes. Sky! The other side!",1.12,.35),
("t1","N","You stop. Then you fall back in.",1.06,.30),
("t2","N","Again. And again. Forever.",1.06,.35),
("q1","N","One friend can pull you out. Who do you call?",1.10,.35)]
o=[]
for i,w,t,s,gp in L:
    a=line(t,6,s*.92,'N',0);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+2.1,1));json.dump(o,open('v.json','w'))
