from r import *
src=open('../../episodes/002-sun-disappears/cov.py').read()
i=src.index('def big(');k=src.index('def spl(');j=k;m=src.index('def hill(');exec(src[i:j]);exec(src[k:m])
def base(P,t=9,ex=.62,k=1.):
    f=post(shade('coast',t,P,1080,1920),ex,1,.012,.25,.45);return np.ascontiguousarray(grade(f,k))
def pair(c,x1,y1,h1,x2,y2,h2,rim):
    fig(c,adult,x1,y1,h1,'07090C',rim);fig(c,girl,x2,y2,h2,'07090C',rim)
    sx=h1/203;hx1,hy1=x1+35*sx,y1-90*sx;hx2,hy2=x2-27*h2/203,y2-100*h2/203
    limb(c,[(x1+27*sx,y1-140*sx),(x1+36*sx,y1-112*sx),(hx1+10,hy1+18),((hx1+hx2)/2+10,hy1+34),(hx2,hy2)],h1*.047,'07090C',rim)
    for fn,x,y,h in((adult,x1,y1,h1),(girl,x2,y2,h2)):c.save();c.translate(x,y);c.scale(h/203,h/203);fn(c);c.set_source_rgba(*hx('07090C'));c.fill();c.restore()
def dark(c,y0,y1,a):
    g=C.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,a);c.set_source(g);c.rectangle(0,y0,W,H-y0);c.fill()
def save(f,n):
    g=f[...,:3];b=cv2.GaussianBlur(g,(0,0),1.3);cv2.imwrite(n,cv2.addWeighted(g,1.3,b,-.3,0),[1,94])
# A: parent and child, wall of water
f=base([0,2.6,2,0,.16,.42,-7,150,88,0,1,.05,.95],11);c=C.Context(surf(f));dark(c,1180,1700,.92);pair(c,455,1385,430,612,1390,262,'DDEBF2');big(c,'THE SEA',1610,215,'FFFFFF',620);big(c,'CAME BACK',1855,240,'FFD21F',960,glow='FF7A00');del c;save(f,'cov-A.jpg')
# B: choice
P1=[-9.9,4.6,-29.5,3.14159,-.10,.62,-7,900,0,0,0,0,.6];a1=shade('coast',9,P1,1080,960,1080,960);a2=shade('coast',9,[24,bed(24,-37.6)+1.7,-37.6,2.15,.22,.66,-7,900,0,0,0,0,.25],1080,960,1080,960)
f=np.ascontiguousarray(grade(post(np.vstack([a1,a2]),.62,1,.012,.25,.3),.6));c=C.Context(surf(f));cam=Cam(P1,960,480);c.save();c.rectangle(0,0,W,960);c.clip();[car(c,cam,x,z,cc,1,.9,k_) for x,z,cc,k_ in reversed(CARS)];c.restore()
fig(c,adult,760,1660,330,'07090C','F2F6E0');c.rectangle(0,948,W,24);c.set_source_rgb(1,1,1);c.fill();big(c,'CAR',300,250,'FFFFFF',430);big(c,'OR HILL?',1880,240,'FFD21F',760);c.new_sub_path();c.arc(540,960,165,0,7);c.set_source_rgb(.85,.10,.05);c.fill();ct_(c,'0:10',1012,140,'FFFFFF');del c;save(f,'cov-B.jpg')
# C: person walking out on the empty seabed, thin line far away
f=base([0,2.6,-1,0,-.02,.40,-7,520,46,0,1,.2,.45],5);c=C.Context(surf(f));dark(c,1330,1800,.75);fig(c,adult,540,1330,470,'07090C','FFF2DC');big(c,"DON'T",300,250,'FF3B1F',560,glow='FF2A00');big(c,'WALK OUT',1800,240,'FFFFFF',940);del c;save(f,'cov-C.jpg')
T=[cv2.imread(f'cov-{k}.jpg') for k in 'ABC'];h=np.hstack([cv2.resize(t,(540,960),interpolation=cv2.INTER_AREA) for t in T]);s=np.hstack([cv2.resize(t,(135,240),interpolation=cv2.INTER_AREA) for t in T]);p=np.zeros((240,1620,3),np.uint8);p[:,:405]=s;cv2.imwrite('covs.jpg',np.vstack([h,p]))
