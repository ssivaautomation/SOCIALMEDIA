from r import *
I=1.;a=im('face')*.95;m=mask('face');o=plate('storm',1.3,.45,.5,.10,.7);o=bolt(o,(250,640),(185,1420),5,1.4,13,8,r=.09);a=a*(1-m)+o*m
a=zoom(a,1.10,620,900);f=np.ascontiguousarray(post(np.ascontiguousarray(a,np.float32),1.0,1,.008,.28,.40));c=C.Context(surf(f))
g=C.LinearGradient(0,0,0,620);g.add_color_stop_rgba(0,0,.02,.08,.7);g.add_color_stop_rgba(1,0,0,0,0);c.set_source(g);c.paint();ct_(c,'STRUCK',360,330,'FFFFFF',w=980,st=.09);ct_(c,'MID-AIR!',1600,300,'FFD21F',w=980,st=.09);del c
cv2.imwrite('cover.jpg',f[...,:3],[1,94])
