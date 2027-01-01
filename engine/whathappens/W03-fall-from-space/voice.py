"""W03: one narrator (N). Second person is right here."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
L=[("h1","N","What happens if you fall from the edge of space?",1.12,.35),
("a1","N","Planes fly here. You are all the way up here! Now, jump.",1.16,.40),
("s1","N","Thirty nine kilometers. No wind. No sound. It feels like you are not even falling.",1.20,.35),
("s2","N","Under one minute later. You are faster than sound!",1.18,.35),
("s3","N","Then, you could start to spin. Too fast, and you black out.",1.20,.35),
("s4","N","Fifteen kilometers. Minus seventy degrees. Ice cold.",1.18,.40),
("t1","N","But here's the twist. The lower you fall, the slower you go! The air is catching you.",1.20,.40),
("q1","N","So, would you jump? Yes, or never?",1.10,.40)]
o=[]
for i,w,t,s,gp in L:
    a=line(t,6,s*.92,'N',0);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+2.1,1));json.dump(o,open('v.json','w'))
