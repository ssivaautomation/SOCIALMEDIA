from r import *
src=open('figs.py').read();exec(src[src.index('def big('):src.index('def spl(')])
f=face(0,1.06);c=C.Context(surf(f));g=C.LinearGradient(0,1000,0,1920);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(.5,0,0,0,.8);g.add_color_stop_rgba(1,0,0,0,.97);c.set_source(g);c.paint()
big(c,"DON'T OPEN",1500,230,'FFFFFF',900);big(c,'THE DOOR',1800,280,'FF2E16',900,glow='FF2A00');del c
cv2.imwrite('cover.jpg',f[...,:3],[1,94])
