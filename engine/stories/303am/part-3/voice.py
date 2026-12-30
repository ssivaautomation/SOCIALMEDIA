"""Cast chosen by Ssiva (audition set 2): narrator 6, Daniel 8 (-1 st), Anna 4. Third person: never 'you'."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
CAST=dict(N=(6,0,'N'),M=(8,-1,'M'),P=(4,0,'P'),D=(4,-.4,'P'),B=(4,0,'P'))
# id, who, caption text, speed, gap after, spoken text if different
L=[("h1","P","Nobody is there.",.86,.95),
("a1","N","Daniel has two wives tonight. One on the phone. One at the door.",.96,.45),
("a2","N","He opens the door camera.",.96,.75),
("a3","M","The corridor is empty.",.94,1.15),
("a4","N","But the knocking does not stop.",.94,.85),
("a5","D","Daniel... I'm right here, my love.",.86,.80),
("a6","N","Then, the camera finds a person.",.94,.75),
("a7","M","Anna... it says someone is there.",.96,.50),
("b1","P","Stay with my voice, Daniel. I love you.",.90,.45,"<breath> Stay with my voice, Daniel. I love you."),
("b0","M","I love you too.",.92,.75),
("b2","N","The box is empty. But it moves closer. And closer.",.88,.95),
("b3","M","She's gone.",.90,1.25),
("s1","D","I see you!",.80,1.0),
("c1","N","The camera knows her face.",.92,1.15),
("c2","M","Anna... why does it say, one year ago?",.94,.80),
("c3","P","Daniel... please. Don't ask me that.",.88,.55)]
o=[]
for i,w,t,s,gp,*sp in L:
    v,p,r=CAST[w];s*=.88 if w=="N" else .97;a=line(sp[0] if sp else t,v,s,r,p);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,w,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+4.3,1));json.dump(o,open('v.json','w'))
