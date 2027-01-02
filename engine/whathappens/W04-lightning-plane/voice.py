"""W04: one narrator (N). Second person is right here."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
L=[("h1","N","What happens if lightning hits your plane?",1.10,.35),
("a1","N","It hits the nose, runs along the metal skin, and jumps off the tail. You are inside!",1.20,.38),
("s1","N","Three. The flash. Night turns into day.",1.16,.32),
("s2","N","Two. The heat. Five times hotter than the surface of the Sun!",1.20,.32),
("s3","N","One. The bang. And your lights could flicker.",1.18,.35),
("s4","N","But the metal carries it around you, not through you.",1.18,.35),
("t1","N","Here's the twist. Your plane may have started it! Planes often trigger lightning.",1.20,.32),
("f1","N","Airliners get hit about once a year.",1.18,.35),
("q1","N","So, in a storm. Window seat, or aisle?",1.10,.40)]
o=[]
for i,w,t,s,gp in L:
    a=line(t,6,s*.92,'N',0);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+2.1,1));json.dump(o,open('v.json','w'))
