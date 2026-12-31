"""Cast chosen by Ssiva (audition set 2): narrator 6, Daniel 8 (-1 st), Anna 4. Third person: never 'you'."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
CAST=dict(N=(6,0,'N'),M=(8,-1,'M'),P=(4,0,'P'),D=(4,-.4,'P'),B=(4,0,'P'))
# id, who, caption text, speed, gap after, spoken text if different
L=[("h1","P","I'm in the bedroom.",.86,.55),
("a1","N","Daniel's wife is on the phone. She told him she was at work.",.99,.40),
("c1","M","Anna... nobody came in.",.94,.45),
("b1","P","I never left you, my love.",.90,.60,"<breath> I never left you, my love."),
("a2","N","Behind him, the bedroom light turns on.",.95,.70),
("c2","M","Anna? Is that you?",.93,.55),
("b2","B","I'm right here.",.84,.65),
("a3","N","Her voice is in the phone. And in the room.",.95,.55),
("a4","N","Then the knocking at the front door stops.",.95,.75),
("d1","D","Daniel... who is in there?",.84,1.25),
("s1","D","I can see you!",.84,.95),
("c3","N","Where should he run? Bedroom, or front door?",.92,.30)]
o=[]
for i,w,t,s,gp,*sp in L:
    v,p,r=CAST[w];s*=.88 if w=="N" else .97;a=line(sp[0] if sp else t,v,s,r,p);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,w,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+2.6,1));json.dump(o,open('v.json','w'))
