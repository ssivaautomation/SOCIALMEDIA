from r import *
src=open('figs.py').read();exec(src[src.index('def big('):src.index('def spl(')])
f=face(0,1.08,1.35);c=C.Context(surf(f));g=C.LinearGradient(0,1000,0,1920);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(.5,0,0,0,.8);g.add_color_stop_rgba(1,0,0,0,.97);c.set_source(g);c.paint()
big(c,'HER OWN',1500,240,'FFFFFF',700);big(c,'FUNERAL?',1800,330,'FF2E16',980,glow='FF2A00');del c
cv2.imwrite('cover.jpg',f[...,:3],[1,94])
