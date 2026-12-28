from r import *
import cairocffi as C
def fin(a,ex,name,draw):
    f=np.ascontiguousarray(post(a,ex,1,.012,.38,.45));c=C.Context(surf(f));draw(c);del c;cv2.imwrite(name,f[...,:3],[1,93])
def grad(c,y0,y1,a0,a1):
    g=C.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,0,0,0,a0);g.add_color_stop_rgba(1,0,0,0,a1);c.set_source(g);c.rectangle(0,min(y0,y1),W,abs(y1-y0));c.fill()
F=dict(w=1080,h=1920)
# A: sun being eaten above Earth
def A(c):ctext(c,'THE SUN',390,300,'FFFFFF',1,.09);ctext(c,'VANISHES',1690,268,'FFC93C',1,.09)
fin(shade('sunS',1.5,[0,.16,1.08,.60,1.1,.0,-.72,.34,-60,0,0,.35],**F),1,'thumb-A.jpg',A)
# B: Earth split between day and frozen dark
a=shade('globe',9,[0,0,.93,130,.1,0,0,1.9,.02,-.85,.3,.45,1,0,0,0],**F);b=shade('globe',9,[0,0,.93,130,.1,1,0,.25,.55,.8,.3,.3,1,0,0,0],**F)
x=np.arange(W)[None,:];y=np.arange(H)[:,None];jag=cv2.GaussianBlur(np.random.default_rng(5).random((H,1)).astype(np.float32),(1,0),sigmaX=0.1,sigmaY=14)if False else np.interp(np.arange(H),np.arange(0,H+60,60),np.random.default_rng(8).uniform(-46,46,len(np.arange(0,H+60,60))))[:,None]
e=x-(540+jag+(960-y)*.16);m=np.clip(e/3,0,1)[...,None].astype(np.float32);gl=np.exp(-np.abs(e)/16)[...,None].astype(np.float32)*np.float32([1.6,1.1,.5])
def B(c):ctext(c,'8 MINUTES',360,262,'FFC93C',1,.09);ctext(c,'LEFT',1640,330,'FFFFFF',1,.09)
fin(a*(1-m)+b*m+gl,1,'thumb-B.jpg',B)
# C: lone vents life under ice
def Cc(c):ctext(c,'NO SUN.',360,300,'FFFFFF',1,.09);ctext(c,'STILL ALIVE?',1560,216,'FF8A3C',1,.09)
fin(shade('vent',43,[-.30,1.05,.98,.16,0],**F),.92,'thumb-C.jpg',Cc)
T=[cv2.imread(f'thumb-{k}.jpg') for k in 'ABC']
big=np.hstack([cv2.resize(t,(540,960),interpolation=cv2.INTER_AREA) for t in T]);sm=np.hstack([cv2.resize(t,(135,240),interpolation=cv2.INTER_AREA) for t in T]);pad=np.zeros((240,1620,3),np.uint8);pad[:,:405]=sm;cv2.imwrite('thumbs.jpg',np.vstack([big,pad]))
