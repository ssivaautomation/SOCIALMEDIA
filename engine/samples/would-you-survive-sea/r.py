from core import *
import cairocffi as C,math,sys,subprocess,os
from tl import S,CH,END,wt
W,H,FPS=1080,1920,30
L.bedpy.restype=ct.c_float
bed=lambda x,z:L.bedpy(ct.c_float(x),ct.c_float(z))
cl=lambda x:max(0.,min(1.,x))
eo=lambda x:1-(1-cl(x))**3
ei=lambda x:cl(x)**2*(3-2*cl(x))
lp=lambda a,b,k:a+(b-a)*k
back=lambda x:1+2.2*(cl(x)-1)**3+1.2*(cl(x)-1)**2
hx=lambda s,a=1:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))+(a,)
def surf(a):return C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_RGB24,W,H)
def rr(c,x,y,w,h,r):
    c.new_sub_path()
    for cx,cy,a in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):c.arc(cx,cy,r,math.radians(a),math.radians(a+90))
    c.close_path()
def word(c,t,x,y,s,col,a=1,st=.13):
    c.select_font_face('Anton');c.set_font_size(s);c.move_to(x,y);c.text_path(t);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.92*a);c.set_line_width(s*st);c.stroke_preserve();c.set_source_rgba(*hx(col,a));c.fill()
def ct_(c,t,y,s,col='FFFFFF',a=1,x=540,k=1):
    c.save();c.translate(x,y);c.scale(k,k);c.select_font_face('Anton');c.set_font_size(s);w=c.text_extents(t)[4];word(c,t,-w/2,0,s,col,a);c.restore()
class Cam:
    def __init__(s,P,vh=1920,cy=960):
        s.O=np.array(P[:3]);y,p=P[3],P[4];s.f=P[5];s.cy=cy
        s.F=np.array([math.cos(p)*math.sin(y),math.sin(p),math.cos(p)*math.cos(y)]);s.R=np.array([math.cos(y),0,-math.sin(y)]);s.U=np.array([-math.sin(p)*math.sin(y),math.cos(p),-math.sin(p)*math.cos(y)])
    def __call__(s,x,y,z):
        v=np.array([x,y,z])-s.O;d=v@s.F
        if d<.3:return None
        k=540/s.f/d;return 540+(v@s.R)*k,s.cy-(v@s.U)*k,k
def person(c,cam,x,z,col,leg,t,run=0,face=1,h=1.72,seed=0):
    q=cam(x,bed(x,z),z)
    if not q:return
    X,Y,k=q;s=k*h/1.72
    if X<-300 or X>1380:return
    c.save();c.translate(X,Y);c.scale(s,-s);w=t*(9.5 if run else 5)+seed;sw=math.sin(w)*(.42 if run else .24)
    c.save();c.scale(1,.16);g=C.RadialGradient(.15,1.8,0,.15,1.8,1.7);g.add_color_stop_rgba(0,.05,.04,.03,.5);g.add_color_stop_rgba(1,.05,.04,.03,0);c.set_source(g);c.arc(.15,1.8,1.7,0,7);c.fill();c.restore()
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    def li(p,wd,co,sh=1):
        r,g,b,_=hx(co);c.set_source_rgba(r*sh,g*sh,b*sh,1);c.set_line_width(wd);c.move_to(*p[0])
        for a in p[1:]:c.line_to(*a)
        c.stroke()
    li([(-.07,.86),(-.10-sw*.25,.46+abs(sw)*.10),(-.10-sw*.55,.07+max(0,-sw)*.35)],.13,leg,.7);li([(.07,.86),(.10+sw*.25,.46+abs(sw)*.10),(.10+sw*.55,.07+max(0,sw)*.35)],.135,leg)
    li([(-.17,1.36),(-.27,1.10),(-.25+sw*.3,.86+(run*.22))],.085,'B98262',.8);li([(.17,1.36),(.27,1.10),(.25+sw*.3,.86+(run*.22))],.085,'C99272')
    c.move_to(-.13,.84);c.curve_to(-.17,1.05,-.22,1.25,-.20,1.38);c.curve_to(-.15,1.47,.15,1.47,.20,1.38);c.curve_to(.22,1.25,.17,1.05,.13,.84);c.close_path();r,g,b,_=hx(col);gr=C.LinearGradient(-.2,0,.2,0);gr.add_color_stop_rgb(0,r*.62,g*.62,b*.62);gr.add_color_stop_rgb(1,r,g,b);c.set_source(gr);c.fill()
    c.arc(0,1.59,.115,0,7);c.set_source_rgb(.72,.52,.40);c.fill();c.arc(0,1.61,.122,0 if face>0 else -.2,math.pi if face<0 else 7);c.set_source_rgb(.14,.09,.07);c.fill();c.restore()
def fish(c,x,y,s,t,ph,col='A9B8C4'):
    f=math.sin(t*13+ph);hop=max(0,math.sin(t*5+ph))**6
    c.save();c.translate(x,y);c.save();c.scale(1,.25);c.arc(0,10,s*.62,0,7);c.set_source_rgba(.06,.05,.03,.45);c.fill();c.restore();c.translate(0,-hop*s*.5-s*.12);c.rotate(f*.28*(1 if hop<.2 else 2)+ph);c.scale(s,s)
    c.move_to(-.50,0);c.curve_to(-.30,-.24,.10,-.24,.34,-.04);c.line_to(.56,-.20+f*.08);c.line_to(.50,0);c.line_to(.56,.20+f*.08);c.line_to(.34,.04);c.curve_to(.10,.22,-.30,.22,-.50,0);c.close_path()
    g=C.LinearGradient(0,-.22,0,.22);r,gg,b,_=hx(col);g.add_color_stop_rgb(0,r*.42,gg*.5,b*.58);g.add_color_stop_rgb(.5,r,gg,b);g.add_color_stop_rgb(1,.95,.96,.95);c.set_source(g);c.fill()
    c.arc(-.34,-.05,.035,0,7);c.set_source_rgb(.04,.04,.05);c.fill();c.set_line_width(.018);c.set_source_rgba(.2,.25,.3,.7);c.arc(-.24,0,.13,-1,1);c.stroke();c.restore()
def boat(c,cam,x,z,s=1,til=-.2):
    q=cam(x,bed(x,z)-.1,z)
    if not q:return
    X,Y,k=q;c.save();c.translate(X,Y);c.scale(k*s,-k*s)
    c.save();c.scale(1,.13);c.arc(.4,1.0,4.2,0,7);c.set_source_rgba(.05,.04,.03,.42);c.fill();c.restore();c.rotate(til)
    def poly(P,col,sh=1):
        c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();r,g,b,_=hx(col);g_=C.LinearGradient(-3,0,3,0);g_.add_color_stop_rgb(0,r*.6*sh,g*.6*sh,b*.6*sh);g_.add_color_stop_rgb(1,r*sh,g*sh,b*sh);c.set_source(g_);c.fill()
    c.move_to(-3.0,1.55);c.curve_to(-2.8,.7,-2.4,.15,-1.6,0);c.line_to(1.7,0);c.curve_to(2.5,.3,3.0,1.1,3.45,2.05);c.line_to(-3.0,1.55);c.close_path();g=C.LinearGradient(0,0,0,2);[g.add_color_stop_rgb(o,*hx(cc)[:3]) for o,cc in((0,'5E2018'),(.36,'7C2A1E'),(.37,'D9DDE0'),(.44,'E9ECEE'),(.45,'1D5C8C'),(1,'2C7AB3'))];c.set_source(g);c.fill()
    poly([(-1.5,1.62),(-1.4,3.05),(.6,3.15),(.95,1.75)],'E8E6DF');poly([(-1.65,3.02),(-1.6,3.22),(.85,3.34),(.8,3.12)],'B8402E');poly([(-1.15,2.25),(-1.12,2.82),(-.35,2.85),(-.35,2.27)],'22323E');poly([(-.15,2.28),(-.15,2.86),(.45,2.89),(.62,2.3)],'22323E')
    c.set_line_width(.08);c.set_source_rgb(.25,.2,.16);c.move_to(1.7,1.8);c.line_to(1.5,4.6);c.stroke();c.set_line_width(.03);c.move_to(1.5,4.6);c.line_to(3.4,2.05);c.move_to(1.5,4.6);c.line_to(-.6,3.2);c.stroke();c.restore()
def car(c,cam,x,z,col,t,br=1,kind=0):
    y=bed(x,z);q=cam(x,y,z)
    if not q or q[1]>2300:return
    X,Y,k=q;c.save();c.translate(X,Y);c.scale(k,-k);top=1.45+kind*.35
    c.save();c.scale(1,.10);c.arc(0,0,1.15,0,7);c.set_source_rgba(0,0,0,.6);c.fill();c.restore()
    for sx in(-.72,.50):rr(c,sx,0,.22,.5,.05);c.set_source_rgb(.04,.04,.045);c.fill()
    r,g,b,_=hx(col);gr=C.LinearGradient(0,.2,0,top);gr.add_color_stop_rgb(0,r*.35,g*.35,b*.35);gr.add_color_stop_rgb(.55,r*.85,g*.85,b*.85);gr.add_color_stop_rgb(1,min(1,r*1.25),min(1,g*1.25),min(1,b*1.25))
    c.move_to(-.86,.24);c.curve_to(-.92,.6,-.90,.85,-.84,.95);c.curve_to(-.74,1.05,-.70,top-.12,-.60,top-.03);c.curve_to(-.4,top+.03,.4,top+.03,.60,top-.03);c.curve_to(.70,top-.12,.74,1.05,.84,.95);c.curve_to(.90,.85,.92,.6,.86,.24);c.close_path();c.set_source(gr);c.fill()
    c.move_to(-.66,.98);c.line_to(-.54,top-.13);c.line_to(.54,top-.13);c.line_to(.66,.98);c.close_path();g_=C.LinearGradient(0,1,0,top);g_.add_color_stop_rgb(0,.03,.04,.05);g_.add_color_stop_rgb(1,.28,.36,.44);c.set_source(g_);c.fill()
    for hx0 in(-.26,.26):c.arc(hx0,1.10,.10,0,7);c.set_source_rgba(.02,.02,.03,.75);c.fill()
    rr(c,-.26,.52,.52,.13,.02);c.set_source_rgb(.88,.88,.82);c.fill();rr(c,-.88,.24,1.76,.15,.05);c.set_source_rgb(r*.25+.04,g*.25+.04,b*.25+.04);c.fill()
    for sx in(-1,1):
        rr(c,sx*.70-.14,.70,.28,.17,.05);c.set_source_rgb(.95,.10,.06);c.fill();g2=C.RadialGradient(sx*.70,.78,0,sx*.70,.78,.62);g2.add_color_stop_rgba(0,1,.16,.08,.62*br);g2.add_color_stop_rgba(1,1,.05,.02,0);c.set_source(g2);c.arc(sx*.70,.78,.62,0,7);c.fill()
    c.restore()
KEY={'WAVE.','MISTAKE.','UP.','HILL?','BIGGER.','AGAIN.','JAMMED.'}
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.4):continue
        if ch[0][3] in('l4',) or (ch[0][3]=='l1' and i>=2):return
        ws=[w[2].upper().rstrip(',') for w in ch];sz=128;c.select_font_face('Anton');c.set_font_size(sz);wd=[c.text_extents(w)[4] for w in ws];sp=32;tot=sum(wd)+sp*(len(ws)-1);sc=min(1.15 if len(ws)<3 else 1,910/tot);k=.86+.14*back((t-ch[0][0]+.04)/.15)
        c.save();c.translate(540,1400);c.scale(k*sc,k*sc);x=-tot/2
        for w,(a,b,*_),d in zip(ws,ch,wd):
            on=a-.03<=t<b+.02 or(t>=b and w in KEY);word(c,w,x,0,sz,('FF4B2B' if w in KEY else 'FFD21F') if on else 'FFFFFF',1 if t>a-.12 else .4);x+=d+sp
        c.restore();return
def clock(c,s,t,al=1):
    col='FF4B2B' if s<=60 else 'FFD21F';p=1+.05*math.exp(-(t%.5)*9)
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(48);tx='TIME LEFT';w=c.text_extents(tx)[4];c.move_to(540-w/2,205);c.text_path(tx);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.75*al);c.set_line_width(9);c.stroke_preserve();c.set_source_rgba(1,1,1,al);c.fill()
    ct_(c,f'{int(s//60)}:{int(s%60):02}',395,180,col,al,k=p)
T1=S['l2'][0]-.12;T2=S['l3'][0]-.15;T3=S['l4'][0]-.12;T4=S['l5'][0]-.12;T5=wt('go','l5')-.08;T6=S['l6'][0]-.30;T7=S['l7'][0]-.10
M1=T2+(T3-T2)*.36;M2=T2+(T3-T2)*.68;A7=wt('leaving','l7')-.1;B7=wt('next','l7')-.25
CUT=[T1,T2,M1,M2,T3,T4,T5,T6,T7,B7]
CARS=[(-7.6,-36,'B8202A',0),(-12.4,-38.5,'D9DCDF',.9),(-7.6,-44,'27506E',.9),(-12.4,-46.5,'1C1E22',0),(-7.6,-51.5,'D8A21E',0),(-12.4,-54.5,'7A8288',1),(-7.6,-60,'F0F0EC',0),(-12.4,-62.5,'8C1F1F',.2),(-7.6,-68,'2E6E4E',.8),(-12.4,-70.5,'E3E3E0',0),(-7.6,-77,'31343A',.3),(-12.4,-80,'A83A1E',0),(-7.6,-88,'D9DCDF',1),(-12.4,-92,'27506E',0),(-7.6,-101,'B8202A',0),(-12.4,-106,'D9DCDF',.4)]
PPL=[(-3.2,9,'E4572E','2B3A55'),(3.9,12,'F2C14E','6B4F3A'),(-6.5,17,'4C9F70','22283A'),(1.0,21,'E9E9E4','3C5A78'),(6.8,25,'7B4FA3','2A2A2E'),(-2.0,31,'2F7FC1','C9B28A'),(-10.5,28,'D94F70','2B3A55'),(4.1,38,'F28C38','30343C'),(-5.2,44,'E9E9E4','6B4F3A')]
_x=np.linspace(0,1,256)
def _lut(k):
    y=_x+(.16+.06*k)*np.sin(2*np.pi*(_x-.5))/ (2*np.pi)*2.6*1.0
    y=np.clip(y,0,1)
    b=y*(1.02+.02*k)+.018*k*(1-y);g=y*(1+.0*k);r=y*(1.02-.055*k)
    return np.stack([b,g,r,y],1)
def grade(f,k):
    g=cv2.LUT(f[...,:3].copy(),(np.clip(_lut(k)[:,:3],0,1)*255).astype(np.uint8).reshape(256,1,3))
    m=cv2.cvtColor(cv2.cvtColor(g,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);g=cv2.addWeighted(g,1.18-.10*k,m,-.18+.10*k,0)
    o=np.empty_like(f);o[...,:3]=g;o[...,3]=255;return o
def shot(P,t,w=540,h=960,hh=1920):return shade('coast',t,P,w,h,1080,hh)
def frame(t):
    ov=[];sh=0;ex=.62;fl=0;bob=lambda a,f:(math.sin(t*f)*a,abs(math.sin(t*f*.5))*a)
    if t<T1:
        b=bob(.018,2.3);Lv=lp(.10,-3.6,ei(t/2.5)**1.1);P=[b[0],2.15+b[1],-4.5+t*.25,.02*math.sin(t*.8),-.15+.028*t,.62-.02*t,Lv,900,0,1,0,0,.0]
        a=shot(P,t*1.6);a_=wt('disappeared','l1')
        def o(c):
            if t>wt('sea','l1')-.35:
                q=back((t-wt('sea','l1')+.35)/.18);ct_(c,'THE SEA JUST',330,176,'FFFFFF',k=lp(1.12,1,q))
            if t>a_-.05:q=back((t-a_+.05)/.18);ct_(c,'DISAPPEARED',540,206,'FFD21F',k=lp(1.12,1,q))
        ov.append(o)
    elif t<T2:
        u=t-T1;b=bob(.03,4.2);P=[.3+b[0],2.0+b[1],1.0+u*.9,-.03+.03*u,-.075,.60,-6.6,900,0,0,0,0,.08+.05*u];a=shot(P,t);cam=Cam(P)
        def o(c):
            boat(c,cam,-13,36,1.25,-.24)
            for i,(x,z,cc,l) in sorted(enumerate(PPL),key=lambda e:-e[1][1]):person(c,cam,x,z+u*1.5,cc,l,t,seed=i*1.7,h=1.72 if i not in(3,) else 1.25)
            for i,(x,z,s) in enumerate(((-1.5,4.7,.34),(1.35,4.3,.40),(.25,6.0,.30),(-2.6,6.6,.32),(2.7,6.3,.3))):
                q=cam(x,bed(x,z),z)
                if q:fish(c,q[0],q[1],s*q[2],t,i*2.1)
            clock(c,300-u*22,t,cl(u/.2))
        ov.append(o)
    elif t<T3:
        u=t-T2
        if t<M1:P=[0,2.4,1,.0,.018,.155-.012*u,-7,lp(900,760,u),26,0,1,.25,.35];sh=2
        elif t<M2:v=t-M1;P=[.1*math.sin(t*5),2.2,1,.0,.034,.235-.015*v,-7,lp(420,345,v),28,0,1,.2,.5];sh=5
        else:v=t-M2;P=[.12*math.sin(t*8),2.1,1,.0,.040+.012*v,.165-.012*v,-7,lp(345,290,v/(T3-M2)),35,0,1,.2,.72];sh=11
        a=shot(P,t*1.3);cam=Cam(P)
        def o(c):
            if t<M1:
                g=1+.08*math.sin(t*9)
            elif t<M2:
                for i,(x,z,cc,l) in sorted(enumerate(PPL),key=lambda e:-e[1][1]):person(c,cam,x*.9,z+16,cc,l,t*.25,seed=i*1.7)
            else:
                v=t-M2
                for i,(x,z,cc,l) in sorted(enumerate(PPL),key=lambda e:-e[1][1]):
                    zz=z*1.5+22-v*7
                    if zz>12:person(c,cam,x*.62,zz,cc,l,t,run=1,face=-1,seed=i*1.7)
            clock(c,lp(238,150,u/(T3-T2)),t)
        ov.append(o)
    elif t<T4:
        u=t-T3;z=1+.03*u
        P1=[-7.6,3.95,-29.5,3.14159,-.075,.62/z,-7,900,0,0,0,0,.45];P2=[17,4.9+bed(17,-28)-bed(17,-26),-27,2.02,.17,.60/z,-7,900,0,0,0,0,.35]
        A1=shot(P1,t,540,480,960);A2=shot(P2,t,540,480,960);a=np.vstack([A1,A2]);sh=3;cam=Cam(P1,960,480)
        def o(c):
            c.save();c.rectangle(0,0,W,960);c.clip();car(c,cam,-7.6,-35.2,'B8202A',t,.35+.35*(math.sin(t*7)>0));c.restore()
            c.rectangle(0,950,W,20);c.set_source_rgb(1,1,1);c.fill()
            q=back(u/.18);ct_(c,'CAR',330,250,'FFFFFF',k=q)
            q=back((u-.42)/.18)
            if u>.42:ct_(c,'HILL',1730,250,'FFFFFF',k=q)
            t0=wt('choose','l4')-.05;R0=(T4-t0)/3
            if t>t0:
                n=3-int((t-t0)/R0);f=((t-t0)/R0)%1;n=max(1,n)
                c.new_sub_path();c.arc(540,960,150,0,7);c.set_source_rgba(.03,.03,.05,.93);c.fill();c.set_line_width(20);c.new_sub_path();c.arc(540,960,150,-math.pi/2,-math.pi/2+2*math.pi*(1-f));c.set_source_rgba(*hx('FF4B2B' if n==1 else 'FFD21F'));c.stroke()
                ct_(c,str(n),1038,215,'FFFFFF',k=1+.35*math.exp(-f*9))
            else:
                c.new_sub_path();c.arc(540,960,105,0,7);c.set_source_rgba(.03,.03,.05,.93);c.fill();ct_(c,'OR',1000,110,'FFD21F')
        ov.append(o)
    elif t<T5:
        u=t-T4;P=[-9.9+.05*math.sin(t*9),4.55+.05*abs(math.sin(t*9)),-29.5-u*1.3,3.14159+.02*math.sin(t*4),-.055,.60,-7,900,0,0,0,0,.55];a=shot(P,t);cam=Cam(P);sh=6
        def o(c):
            for x,z,cc,k in reversed(CARS):car(c,cam,x,z,cc,t,.8,k)
            clock(c,lp(95,72,u/(T5-T4)),t)
        ov.append(o)
    elif t<T6:
        u=(t-T5)/(T6-T5);x=lp(24,58,u);pz=lambda x:-34-.62*(x-18)+5*math.sin(x*.13);z=pz(x);x2=x+9;z2=pz(x2);y=bed(x,z)+1.65+.11*abs(math.sin(t*10));yaw=math.atan2(9,z2-z)
        P=[x,y,z,yaw+.035*math.sin(t*5),.20+.03*math.sin(t*10),.70,-7,900,0,0,0,0,.5];a=shot(P,t);sh=9;ov.append(lambda c:clock(c,lp(66,4,u),t))
    elif t<T7:
        u=t-T6;y=bed(60,-62)+3.0;P=[60,y,-62,lp(-1.02,-1.30,ei(u/2.4)),-.36,.72,-1.2,lp(-18,-150,ei(u/2.5)**.9),9.5,0,0,0,.45];a=shot(P,t*1.2);sh=10*math.exp(-u*1.2)+3
    else:
        u=t-T7;y=bed(60,-62)+3.0
        if t<B7:q=ei((t-A7)/1.5);P=[60,y,-62,lp(-1.0,-.80,ei(u/2.2)),-.30,.70-.03*u,lp(6.2,-7.5,q),900,0,0,0,0,lp(.45,.6,q)];a=shot(P,t)
        else:
            v=t-B7;P=[60,y+1.0,-62,-.42,lp(-.05,-.012,ei(v/1.5)),lp(.34,.235,ei(v/1.6)),-7,lp(900,720,v/1.9),lp(60,72,v),0,1,.12,.85];a=shot(P,t*1.2);sh=2+4*cl(v)
            if t>END-.28:a=a*(1-cl((t-END+.28)/.26))
    f=post(a,ex,int(t*FPS),.022,.22,.42)
    f=grade(f,cl((t-T1)/3))
    f=np.ascontiguousarray(f);c=C.Context(surf(f))
    pre=[o for o in ov]
    # scene objects first, shake applies to all, then captions stay steady
    for o in pre:o(c)
    del c
    if sh>.5:
        q=np.random.default_rng(int(t*FPS));p=t*19;dx=sh*(math.sin(p)+.6*q.uniform(-1,1));dy=sh*(math.cos(p*1.3)+.6*q.uniform(-1,1));z=1+sh/260;f=cv2.warpAffine(f,np.float32([[z,0,dx+540*(1-z)],[0,z,dy+960*(1-z)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    f=np.ascontiguousarray(f);c=C.Context(surf(f));caps(c,t);del c;f=f[...,:3]
    b=max([-9]+[x for x in CUT if x<=t])
    if t-b<.10 and b in(M2,T3,T4,B7):f=cv2.addWeighted(f,1,np.full_like(f,255),.5*(1-(t-b)/.10),0)
    return cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
if __name__=='__main__':
    if sys.argv[1]=='still':
        fs=[cv2.resize(frame(float(x)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];n=6;fs+=[fs[0]*0]*(-len(fs)%n);cv2.imwrite('sheet.jpg',np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)])[...,::-1],[1,88])
    elif sys.argv[1]=='cuts':print(END,CUT)
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset veryfast -threads 2 -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f/FPS).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
