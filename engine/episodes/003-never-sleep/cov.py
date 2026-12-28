from r import *
import cairocffi as C
F=dict(w=1080,h=1920)
def big(c,t,y,s,col,w=None,al=540,st=.07,glow=None):
    c.select_font_face('Anton');c.set_font_size(s);e=c.text_extents(t)
    if w:s=s*w/e[2];c.set_font_size(s);e=c.text_extents(t)
    x=al-e[2]/2-e[0]
    if glow:
        for k in(90,60,34):
            c.move_to(x,y);c.text_path(t);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(k);c.set_source_rgba(*hx(glow,.07));c.stroke()
    c.move_to(x+7,y+10);c.text_path(t);c.set_source_rgba(0,0,0,.75);c.fill()
    c.move_to(x,y);c.text_path(t);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,1);c.set_line_width(s*st);c.stroke_preserve();c.set_source_rgba(*hx(col));c.fill()
def spl(c,P,close=True):
    if close and sum(P[k][0]*P[(k+1)%len(P)][1]-P[(k+1)%len(P)][0]*P[k][1] for k in range(len(P)))<0:P=P[::-1]
    n=len(P)
    c.move_to(*P[0])
    for k in range(n if close else n-1):
        p0,p1,p2,p3=(P[(k+q)%n] if close else P[max(0,min(n-1,k+q))] for q in(-1,0,1,2))
        c.curve_to(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    if close:c.close_path()

def woman(c): # seen from behind: loose hair, long coat, boots
    for sd in(-1,1):spl(c,[(sd*13,-60),(sd*14.5,-40),(sd*12.5,-24),(sd*13,-10),(sd*16,-3),(sd*15,1),(sd*4,1),(sd*4,-6),(sd*4.5,-26),(sd*3,-60)])
    spl(c,[(-7,-166),(-18,-160),(-24,-152),(-27,-136),(-30,-116),(-33,-98),(-31,-88),(-26,-87),(-24,-98),(-21,-116),(-19,-128),(-17,-112),(-20,-92),(-25,-66),(-28,-46),(-12,-42),(4,-43),(27,-47),(25,-66),(20,-92),(17,-112),(19,-128),(22,-114),(25,-98),(27,-87),(32,-88),(33,-98),(30,-116),(27,-136),(24,-152),(18,-160),(7,-166)])
    spl(c,[(0,-201),(-8,-199),(-13,-191),(-14,-180),(-16,-168),(-19,-154),(-17,-140),(-12,-133),(-6,-137),(0,-131),(7,-136),(13,-134),(18,-143),(18,-156),(15,-170),(14,-182),(12,-192),(7,-199)])
def man(c): # hands in pockets, collar up
    for sd,dx in((-1,-1),(1,2)):spl(c,[(sd*21,-92),(sd*22+dx,-64),(sd*18+dx,-44),(sd*19+dx,-24),(sd*16+dx,-8),(sd*22+dx,-2),(sd*21+dx,1),(sd*7+dx,1),(sd*6+dx,-8),(sd*7+dx,-26),(sd*5+dx,-46),(sd*2,-72),(sd*-1,-90)])
    spl(c,[(-7,-170),(-12,-162),(-25,-157),(-31,-148),(-35,-130),(-40,-112),(-37,-103),(-27,-93),(-22,-92),(-22,-84),(0,-81),(22,-84),(22,-92),(27,-93),(37,-103),(40,-112),(35,-130),(31,-148),(25,-157),(12,-162),(7,-170)])
    for sd in(-1,1):
        c.new_sub_path();spl(c,[(sd*26,-126),(sd*30,-113),(sd*24,-106),(sd*22,-118)])
    spl(c,[(-9,-166),(-10,-178),(-12,-186),(-11,-195),(-5,-201),(3,-202),(10,-197),(12,-187),(10,-178),(9,-166)])
def boy(c): # pyjamas, messy hair, teddy bear in one hand
    for sd in(-1,1):spl(c,[(sd*18,-84),(sd*18,-50),(sd*17,-14),(sd*22,-4),(sd*21,1),(sd*4,1),(sd*4,-8),(sd*4,-50),(0,-84)])
    spl(c,[(-7,-148),(-19,-142),(-25,-130),(-30,-108),(-36,-86),(-30,-80),(-24,-90),(-20,-106),(-21,-78),(0,-74),(21,-78),(20,-106),(24,-90),(30,-80),(36,-86),(30,-108),(25,-130),(19,-142),(7,-148)])
    spl(c,[(-6,-142),(-12,-148),(-18,-156),(-20.5,-168),(-20,-182),(-16,-193),(-8,-200),(-1,-199),(4,-203),(9,-199),(16,-194),(20,-184),(20.5,-168),(18,-156),(12,-148),(6,-142)])
    spl(c,[(33,-84),(27,-74),(30,-62),(25,-50),(24,-38),(30,-32),(36,-38),(41,-31),(48,-37),(46,-52),(43,-62),(47,-74),(41,-85)])
    for ex in(29,45):c.new_sub_path();c.arc(ex,-84,5,0,7)
def fig(c,fn,x,y,h,col,rim,rw=3,flip=1):
    c.save();c.translate(x,y);k=h/203;c.scale(k*flip,k)
    for w,al in((rw*3.2,.18),(rw*1.7,.4),(rw,.95)):
        c.new_path();fn(c);c.set_source_rgba(*hx(rim,al));c.set_line_width(w);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    c.new_path();fn(c);c.set_fill_rule(C.FILL_RULE_WINDING);c.set_source_rgba(*hx(col));c.fill();c.restore()
def limb(c,P,w,col,rim):
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    for ww,cc in((w+7,rim),(w,col)):
        spl(c,P,False);c.set_line_width(ww);c.set_source_rgba(*hx(cc));c.stroke()
def hill(c,y0,col,seed,amp=26,rim=None,peak=0):
    n=np.random.default_rng(seed);p=np.interp(np.arange(0,1090,6),np.arange(0,1140,60),n.uniform(-amp,amp,19))+np.interp(np.arange(0,1090,6),np.arange(0,1110,18),n.uniform(-5,5,62))
    X=np.arange(0,1090,6);Y=y0+p-peak*np.exp(-((X-540)/300)**2)
    c.move_to(0,H)
    for a,b in zip(X,Y):c.line_to(a,b)
    c.line_to(W,H);c.close_path()
    if rim:c.set_source_rgba(*hx(rim,.9));c.set_line_width(7);c.stroke_preserve()
    c.set_source_rgba(*hx(col));c.fill()
def glow(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*hx(col,a));g.add_color_stop_rgba(1,*hx(col,0));c.set_source(g);c.paint()
def out(a,ex,name,fn,vig=.35):
    f=np.ascontiguousarray(post(a,ex,1,.012,.30 if 'B' in name else .45,vig));c=C.Context(surf(f));fn(c);del c
    g=f[...,:3].copy();b=cv2.GaussianBlur(g,(0,0),1.3);g=cv2.addWeighted(g,1.35,b,-.35,0);cv2.imwrite(name,g,[1,94]);return g

def dark(c,y0,y1,a):
    g=C.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,0,0,0,a);c.set_source(g);c.rectangle(0,y0,W,H-y0);c.fill()
F=dict(w=1080,h=1920)
# A giant sleepless eye fills the sky over one person
a=shade('eye',1,[0,.40,.98,1.06,.30,1.15,0,.75,0,-.02,0],**F)
def A(c):
    dark(c,980,1330,.96);glow(c,540,1190,420,'5FB8FF',.42);hill(c,1330,'020408',5,14,'6FC4FF',70)
    fig(c,woman,540,1264,350,'020306','BFE6FF')
    big(c,'NEVER SLEEP',1572,230,'FFD21F',980,glow='0A3A66');big(c,'AGAIN',1838,240,'FFFFFF',560)
out(a,1.12,'cov-A.jpg',A)
# B 3 am, man at the window, the whole city awake
b=shade('city',3,[.5,2.9,-3.2,.02,.02,.62,99,.88,0,.25,1.15,.9,.8,0,0,0],**F)
def B(c):
    c.set_source_rgba(*hx('05060A'))
    for x,y,w,h in((0,0,46,H),(W-46,0,46,H),(0,0,W,60),(520,0,26,1330),(0,1300,W,H)):c.rectangle(x,y,w,h);c.fill()
    glow(c,540,1260,640,'FF9A3C',.28);dark(c,1240,1420,1)
    fig(c,man,540,1500,900,'030306','FFC27A',2)
    c.save();c.rectangle(0,1330,W,H);c.clip();dark(c,1290,1420,1);c.restore()
    big(c,'3:00 AM',330,250,'FF3B2A',760,glow='FF1A00');big(c,'NOBODY',1612,230,'FFFFFF',640);big(c,'IS ASLEEP',1846,220,'FFD21F',900)
out(b,1.1,'cov-B.jpg',B)
# C the last dream: colour on one side, nothing on the other
P=[-.05,1.75,-.2,.05,.16,.60,1,2.05,.95];d=shade('dream',2.2,P,**F);n=shade('dream',2.2,P[:6]+[.42]+P[7:],**F);g=n.mean(2,keepdims=True)
y,x=np.mgrid[0:H,0:W].astype(np.float32);e=x-(600+90*np.sin(y/210)+34*np.sin(y/57+1)+16*np.sin(y/23));m=np.clip(e/60,0,1)[...,None];C_=d*(1-m)+g*np.float32([.55,.42,.40])*m+np.exp(-np.abs(e-20)/16)[...,None]*np.float32([1.2,.6,1.5])*.8
def Cc(c):
    dark(c,1290,1500,.97);glow(c,500,1180,420,'FFB3E0',.25)
    spl(c,[(-60,1392),(240,1352),(520,1338),(840,1354),(1140,1396),(1140,1960),(-60,1960)]);c.set_source_rgba(*hx('07030C'));c.fill()
    fig(c,boy,520,1352,470,'050208','FFC9EA')
    big(c,'NO MORE',1590,210,'FFFFFF',640);big(c,'DREAMS',1850,270,'FF7FC8',800,glow='7A1F66')
out(C_,1.0,'cov-C.jpg',Cc)
T=[cv2.imread(f'cov-{k}.jpg') for k in 'ABC'];h=np.hstack([cv2.resize(t,(540,960),interpolation=cv2.INTER_AREA) for t in T]);s=np.hstack([cv2.resize(t,(135,240),interpolation=cv2.INTER_AREA) for t in T]);p=np.zeros((240,1620,3),np.uint8);p[:,:405]=s;cv2.imwrite('covs.jpg',np.vstack([h,p]))
