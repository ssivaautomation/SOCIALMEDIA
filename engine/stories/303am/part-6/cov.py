from r import *
src=open('figs.py').read();exec(src[src.index('def big('):src.index('def spl(')])
f=tint(0,1.34,1.05,0,-70);f[...,:3]=np.clip(f[...,:3]*(1-.80*np.clip((430-xx)/330,0,1))[...,None],0,255);c=C.Context(surf(f));dark(c,((0,0),(.52,0),(.72,.75),(1,.97)))
big(c,'WHICH ONE',1450,232,'FFFFFF',900);big(c,'IS HUMAN?',1750,290,'FF2E16',980,glow='FF2A00');del c
cv2.imwrite('cover.jpg',f[...,:3],[1,94])
