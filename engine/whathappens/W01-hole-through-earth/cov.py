from r import *
a=tun(.2,0,-.05,0,0,.02,.1,1.0,h=1.32,sun=1.3,lamp=.2);a=man(a,'man',540,1090,.74,-.12,1.15);f=np.ascontiguousarray(post(a,1.,1,.008,.30,.36));c=C.Context(surf(f))
g=C.LinearGradient(0,0,0,760);g.add_color_stop_rgba(0,0,0,0,.6);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.paint();ct_(c,'FALL THROUGH',330,250,'FFFFFF',w=980,st=.09);ct_(c,'THE EARTH?',640,300,'FFD21F',w=980,st=.09);del c
cv2.imwrite('cover.jpg',f[...,:3],[1,94])
