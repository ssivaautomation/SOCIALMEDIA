from r import *
a=fall(39,.55,.16,.62,1400,60,0,.3);a=man(a,'face',540,1075,1.30,-.07,1.1);f=np.ascontiguousarray(post(np.ascontiguousarray(a,np.float32),1.05,1,.008,.25,.36));c=C.Context(surf(f))
g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,0,0,0,.65);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.paint();ct_(c,'JUMP FROM',330,255,'FFFFFF',w=980,st=.09);ct_(c,'SPACE?',1790,330,'FFD21F',w=980,st=.09);del c
cv2.imwrite('cover.jpg',f[...,:3],[1,94])
