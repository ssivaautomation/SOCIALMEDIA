"""Cast chosen by Ssiva (audition set 2): narrator 6, Daniel 8 (-1 st), Anna 4. Third person: never 'you'."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
CAST=dict(N=(6,0,'N'),M=(8,-1,'M'),P=(4,0,'P'),D=(4,-.4,'P'),B=(4,0,'P'))
# id, who, caption text, speed, gap after, spoken text if different
L=[("h1","D","One of us is not human.",.86,.55),
("a1","N","Daniel's wife is in the bedroom. She is also at his front door.",.97,.50),
("b1","P","Don't let her in, my love.",.92,.45,"<breath> Don't let her in, my love."),
("d1","D","She's lying. I'm your wife.",.88,.55),
("c1","M","Anna... I just want you home.",.88,.95),
("a2","N","Then the handle turns. And every light goes out.",.95,.70),
("c2","M","Anna?",.88,1.35),
("b2","B","Come to me.",.82,.70),
("a3","N","Two voices. One on each side of him.",.95,1.45),
("s1","D","Choose me!",.84,.95),
("c3","N","Who is his real wife? Left, or right?",.92,.30)]
o=[]
for i,w,t,s,gp,*sp in L:
    v,p,r=CAST[w];s*=.88 if w=="N" else .97;a=line(sp[0] if sp else t,v,s,r,p);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,w,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+2.6,1));json.dump(o,open('v.json','w'))
