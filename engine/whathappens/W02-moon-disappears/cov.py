from r import *
a=sea(1.,1.,-.62,.35,.75,1.0,.3,cl_=.3);k=.46;a=moon(a,770,720,460,k,br=1.15,halo=.9);a=man(a,'moon',430,1130,1.16,0,1.1);f=np.ascontiguousarray(post(a,1.05,1,.008,.30,.36));c=C.Context(surf(f))
dust(c,0,k,730,690,470,200);g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,0,0,0,.65);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.paint();ct_(c,'NO MOON',330,290,'FFFFFF',w=980,st=.09);ct_(c,'TONIGHT?',1740,290,'FFD21F',w=980,st=.09);del c
cv2.imwrite('cover.jpg',f[...,:3],[1,94])
