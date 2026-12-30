"""Cast chosen by Ssiva (audition set 2): narrator 6, Daniel 8 (-1 st), Anna 4. Third person: never 'you'."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
CAST=dict(N=(6,0,'N'),M=(8,-1,'M'),P=(4,0,'P'),D=(4,-.4,'P'),B=(4,0,'P'))
# id, who, caption text, speed, gap after, spoken text if different
L=[("h1","P","She's wearing my face.",.88,.95),
("a1","N","Daniel's wife is on the phone. And she is knocking at his door.",.98,.40),
("a2","N","Only one of them is real.",.90,.50),
("a3n","N","So Daniel asks them both.",.96,.35),
("a3","M","Anna. What did I whisper to you, the night we got married?",.98,.45),
("a4","N","Nobody else heard it.",.92,.95),
("a5","P","Daniel... I could never forget that.",.92,.40,"<breath> Daniel... I could never forget that."),
("a6","D","Daniel... I remember every word.",.88,.65),
("a7","N","And then, they both answer.",.94,.55),
("b5","B","I will always come home to you.",.86,.75),
("b6","N","Word for word. At the same time.",.92,.70),
("b7","P","Daniel... how does she know that?",.92,.45),
("b8","N","He looks through the peephole.",.96,.80),
("c1","D","I will always come home to you.",.84,.40),
("c2","N","That is her voice. But her lips are not moving.",.90,2.25),
("s1","D","Let me in!",.80,1.0),
("d1","P","Daniel, listen. Open the door camera. Look at what is really there.",1.0,.45)]
o=[]
for i,w,t,s,gp,*sp in L:
    v,p,r=CAST[w];s*=.88 if w=="N" else .97;a=line(sp[0] if sp else t,v,s,r,p);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,w,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+4.3,1));json.dump(o,open('v.json','w'))
