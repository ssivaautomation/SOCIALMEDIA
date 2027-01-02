"""W04: one narrator (N). Second person is right here."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
L=[("h1","N","What happens if lightning hits your plane?",1.10,.35),
("a1","N","It hits the nose, runs along the metal skin, and jumps off the tail. You are inside!",1.20,.38),
("s1","N","Five. The flash. Night turns into day.",1.16,.32),
("s3","N","Four. The bang. And your lights could flicker.",1.18,.32),
("s2","N","Three. The heat. Five times hotter than the surface of the Sun!",1.20,.35),
("fu","N","Two. The fuel. It sits inside the wings! So the skin there is extra thick. Lightning should not burn through.",1.20,.35),
("co","N","One. The computers. They help fly the plane. So the wires are shielded, and there are backups.",1.20,.38),
("s4","N","The metal carries it around you, not through you.",1.18,.38),
("mo","N","But many new planes are not made of metal. So a thin metal net is hidden inside the skin!",1.20,.38),
("t1","N","Now, the twist. Your plane may have started it!",1.18,.30),
("p1","N","About nine in ten strikes may be triggered by the plane itself.",1.20,.35),
("f1","N","Airliners get hit about once a year. Maybe yours was too.",1.18,.38),
("q1","N","So, in a storm. Window seat, or aisle?",1.10,.40)]
o=[]
for i,w,t,s,gp in L:
    a=line(t,6,s*.92,'N',0);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+2.1,1));json.dump(o,open('v.json','w'))
