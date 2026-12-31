from r import *
src=open('figs.py').read();exec(src[src.index('def big('):src.index('def spl(')])
f=view(0,'cover',.44,.33,1.16,1.6,560,700,1.45);c=C.Context(surf(f));dark(c,((0,0),(.52,0),(.72,.75),(1,.97)))
big(c,'ALREADY',1475,250,'FFFFFF',860);big(c,'INSIDE?',1800,330,'FF2E16',980,glow='FF2A00');del c
cv2.imwrite('cover.jpg',f[...,:3],[1,94])
