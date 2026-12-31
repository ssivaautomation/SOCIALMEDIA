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
def adult(c):
    spl(c,[(-9,-170),(-10.5,-180),(-11.5,-188),(-9,-196),(-3,-199.5),(4,-200),(9.5,-196),(11.5,-188),(10.5,-180),(8.5,-172),(4,-167),(-4,-167)])
    spl(c,[(-6,-174),(-6,-164),(-15,-160),(-25,-155),(-29,-146),(-31,-128),(-34,-110),(-37,-94),(-35,-86),(-30,-86),(-28,-95),(-25,-112),(-22,-124),(-22,-104),(-25,-84),(-10,-81),(8,-82),(24,-85),(22,-104),(21,-124),(24,-112),(27,-96),(30,-86),(35,-85),(37,-93),(34,-110),(31,-128),(28,-146),(24,-155),(14,-160),(6,-164),(6,-174)])
    for sd,dx in((-1,-2),(1,3)):
        spl(c,[(sd*22+dx*.3,-88),(sd*22+dx,-62),(sd*19+dx,-46),(sd*20+dx,-24),(sd*17+dx,-8),(sd*24+dx,-2),(sd*23+dx,1),(sd*8+dx,1),(sd*7+dx,-6),(sd*8+dx,-24),(sd*6+dx,-46),(sd*3+dx*.5,-70),(sd*0.5,-84)])
def girl(c):
    spl(c,[(-13,-172),(-15,-184),(-10,-197),(0,-201),(11,-197),(15,-184),(14,-172),(17,-160),(19,-146),(14,-141),(8,-146),(0,-144),(-8,-146),(-14,-141),(-18,-148),(-16,-160)])
    spl(c,[(-6,-158),(-18,-150),(-22,-138),(-25,-118),(-29,-100),(-25,-96),(-20,-104),(-16,-122),(-17,-108),(-26,-82),(-34,-62),(-14,-57),(14,-57),(34,-62),(26,-82),(17,-108),(17,-130),(19,-150),(6,-158)])
    for sd in(-1,1):spl(c,[(sd*16,-62),(sd*15,-40),(sd*15,-14),(sd*21,-3),(sd*20,1),(sd*6,1),(sd*5,-6),(sd*6,-30),(sd*4,-62)])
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
# A family under the dying Sun
def A(c):
    glow(c,540,1180,560,'FFB347',.35);hill(c,1330,'070406',3,18,'FF9A3C',95)
    fig(c,adult,470,1262,400,'050305','FFC97A');fig(c,girl,622,1264,238,'050305','FFC97A')
    limb(c,[(530,1010),(552,1066),(572,1112),(594,1128),(608,1100)],19,'050305','FFC97A')
    c.save();c.translate(470,1262);c.scale(400/203,400/203);adult(c);c.set_source_rgba(*hx('050305'));c.fill();c.restore()
    c.save();c.translate(622,1264);c.scale(238/203,238/203);girl(c);c.set_source_rgba(*hx('050305'));c.fill();c.restore()
    big(c,'8 MINUTES',1580,250,'FFD21F',980,glow='FF7A00');big(c,'LEFT',1838,240,'FFFFFF',420)
a1=shade('sunS',1.5,[.0,.30,1.12,.50,1.12,5,5,.0,0,0,0,.35],**F);out(a1,1.05,'cov-A.jpg',lambda c:(A(c)))
# B black Sun over a lone person
a=shade('sunS',2.4,[0,.26,.80,0,1.15,5,5,0,0,0,0,.5],**F);y,x=np.mgrid[0:H,0:W].astype(np.float32);X=(x-540)/540;Y=-(y-960)/540;r=np.hypot(X,Y-.26)
m=np.clip((.80-r)*200,0,1)[...,None];rim=np.exp(-np.abs(r-.805)*60)[...,None]*np.float32([.9,1.6,3.2]);b_=a*(1-m)*np.float32([.35,.5,1.25])+rim*.8
def B(c):
    glow(c,540,1250,520,'FF5A1F',.30);hill(c,1345,'070406',9,16,'FF6A2A',80)
    fig(c,adult,540,1276,380,'040203','FFB070')
    big(c,"IT'S ALREADY",1530,200,'FFFFFF',860);big(c,'GONE',1845,300,'FF3B1F',600,glow='FF2A00')
out(b_,1.0,'cov-B.jpg',B)
# C today / next week
d=shade('land',9,[-.35,.20,-2.4,.02,.10,.62,.02,.42,1,0,0,-2,0],**F);n=shade('land',33,[-.35,.20,-2.4,.02,.10,.62,.02,.42,0,1.05,1,-2,.9,1.5,.45],**F)
def split(x):return 540
mm=np.clip((x-(620-(y-0)*.083))/3,0,1)[...,None];e=np.abs(x-(620-y*.083));C_=d*.95*np.float32([.78,.95,1.18])*(1-mm)+n*1.25*mm+np.exp(-e/7)[...,None]*3
def Cc(c):
    glow(c,540,1330,300,'000000',.25);fig(c,adult,552,1500,640,'06080F','E8F6FF',2)
    c.save();c.rectangle(0,0,W,H);c.clip();big(c,'TODAY',360,170,'FFD21F',470,278);big(c,'NEXT',290,170,'7FE0FF',330,835);big(c,'WEEK',480,170,'7FE0FF',360,835);c.restore()
    big(c,'NO SUN',1790,280,'FFFFFF',800)
out(C_,.95,'cov-C.jpg',Cc)
T=[cv2.imread(f'cov-{k}.jpg') for k in 'ABC'];h=np.hstack([cv2.resize(t,(540,960),interpolation=cv2.INTER_AREA) for t in T]);s=np.hstack([cv2.resize(t,(135,240),interpolation=cv2.INTER_AREA) for t in T]);p=np.zeros((240,1620,3),np.uint8);p[:,:405]=s;cv2.imwrite('covs.jpg',np.vstack([h,p]))
