from r import *
a=tun(.2,.1,.1,6,.02,.02,.7,.75,heat=.5,st=.8,lamp=.8);a=man(a,'man',540,1010,1.22,-.03,1.12);f=np.ascontiguousarray(post(a,1.,1,.008,.30,.36));c=C.Context(surf(f))
g=C.LinearGradient(0,0,0,560);g.add_color_stop_rgba(0,0,0,0,.6);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.paint();ct_(c,'NO BOTTOM',360,330,'FFD21F',w=980,st=.09);ct_(c,'YOU FELL IN',1610,200,'FFFFFF',w=900,st=.10);del c
cv2.imwrite('cover.jpg',f[...,:3],[1,94])
