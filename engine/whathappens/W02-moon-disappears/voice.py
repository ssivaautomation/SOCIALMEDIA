"""W02: one narrator (N). Second person is right here."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
L=[("h1","N","What happens if the Moon disappears tonight?",1.10,.40),
("a1","N","The Moon holds the Earth, like an invisible rope. Now, it snaps!",1.15,.55),
("s1","N","Tonight. The darkest night of your life. Every single night.",1.14,.35),
("s2","N","Tomorrow. The sea loses its pull. Tides shrink by more than half.",1.21,.30),
("s3","N","Soon. Birds that follow the Moon could lose their way.",1.16,.30),
("s4","N","Millions of years. The Earth could wobble and tip. And a new ice age could begin.",1.20,.45),
("t1","N","But here's the twist. The Moon is already leaving. About as fast as your fingernails grow!",1.22,.45),
("q1","N","You can only keep one. The Moon, or the stars?",1.10,.40)]
o=[]
for i,w,t,s,gp in L:
    a=line(t,6,s*.92,'N',0);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+2.1,1));json.dump(o,open('v.json','w'))
