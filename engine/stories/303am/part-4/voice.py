"""Cast chosen by Ssiva (audition set 2): narrator 6, Daniel 8 (-1 st), Anna 4. Third person: never 'you'."""
import sys,json,soundfile as sf,numpy as np;sys.path.insert(0,'/home/claude/kit/tts');from vox import line
CAST=dict(N=(6,0,'N'),M=(8,-1,'M'),P=(4,0,'P'),D=(4,-.4,'P'),B=(4,0,'P'))
# id, who, caption text, speed, gap after, spoken text if different
L=[("h1","D","This is my funeral.",.84,.62),
("a1","N","Daniel's wife is on the phone. Someone with her face slides a photo under his door.",.99,.40),
("a2","M","A funeral... one year ago?",.96,.45),
("b1","P","Don't look, my love. Hold on to my voice.",.95,.40,"<breath> Don't look, my love. Hold on to my voice."),
("a3","N","He reads the name on the grave.",.98,.40),
("c1","M","Anna... it's your name.",.92,.55),
("b2","P","I'm still here. I love you.",.90,1.0),
("d1","D","You cried all night, my love.",.86,.70),
("a4","N","And in the photo, she is standing behind him.",.95,1.1),
("s1","D","Turn around!",.84,.95),
("c2","N","One Anna is dead. Which one?",.92,.30)]
o=[]
for i,w,t,s,gp,*sp in L:
    v,p,r=CAST[w];s*=.88 if w=="N" else .97;a=line(sp[0] if sp else t,v,s,r,p);a=a/abs(a).max()*.9;sf.write(i+'.wav',a,44100);o.append([i,w,t,len(a)/44100,gp]);print(i,w,round(len(a)/44100,2),end='  ')
print('\ntotal',round(sum(x[3]+x[4] for x in o)+2.6,1));json.dump(o,open('v.json','w'))
