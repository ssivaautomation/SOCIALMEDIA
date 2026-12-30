from core import *
import cairocffi as C,math,sys,subprocess,os
from tl import S,CH,END,VO,wt
W,H,FPS=1080,1920,30
T_=ct.CDLL('./w.so')
cl=lambda x:max(0.,min(1.,x));eo=lambda x:1-(1-cl(x))**3;ei=lambda x:cl(x)**2*(3-2*cl(x));lp=lambda a,b,k:a+(b-a)*k;back=lambda x:1+2.2*(cl(x)-1)**3+1.2*(cl(x)-1)**2
hx=lambda s,a=1:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))+(a,)
def surf(a):return C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_RGB24,W,H)
def pop(c):c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD)
def ct_(c,t,y,s,col='FFFFFF',a=1,x=540,k=1,f='Anton',st=.13,w=None):
    c.save();c.translate(x,y);c.scale(k,k);c.select_font_face('Anton') if f=='Anton' else pop(c);c.set_font_size(s);ww=c.text_extents(t)[4]
    if w and ww>w:s*=w/ww;c.set_font_size(s);ww=c.text_extents(t)[4]
    c.move_to(-ww/2,0);c.text_path(t);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.92*a);c.set_line_width(s*st);c.stroke_preserve();c.set_source_rgba(*hx(col,a));c.fill();c.restore()
def tun(t,cx=0,cy=0,z=0,lx=0,ly=0,roll=0,f=.8,heat=0,ex=0,h=0,st=1,lamp=1,core=0,sun=0):
    o=np.zeros((960,540,3),np.float32);p=np.array([cx,cy,z,lx,ly,roll,f,heat,ex,h,st,lamp,core,sun,0],np.float32);T_.tun(ptr(o),540,960,ct.c_float(t),ptr(p));return cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC)
_m={}
def man(a,n,x,y,s,rot=0,L=1.,tint=(1,1,1),blur=0):
    """paste the rendered man (premultiplied) on a float BGR frame; s=1 fills the width"""
    if s<.99:n+="w";s*=3.2
    if n not in _m:
        q=cv2.imread(f'img/{n}.png',-1).astype(np.float32)/255;q[...,:3]=q[...,:3]**np.float32([2.15,1.95,1.75])*1.0
        k=q.shape[0];al=np.clip((np.arange(k)[::-1])/(k*.16),0,1)**1.2   # legs melt into the dark
        q[...,3]*=al[:,None];q[...,:3]*=q[...,3:];_m[n]=[q]+[cv2.resize(q,None,fx=.5**i,fy=.5**i,interpolation=cv2.INTER_AREA) for i in(1,2,3)]
    lv=min(3,max(0,int(math.log2(max(1,_m[n][0].shape[1]/(W*s))))));q=_m[n][lv];hh,ww=q.shape[:2];k=W*s/ww;c_,s_=math.cos(rot)*k,math.sin(rot)*k;M=np.float32([[c_,-s_,x-(c_*ww/2-s_*hh*.42)],[s_,c_,y-(s_*ww/2+c_*hh*.42)]])
    q=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_LINEAR)
    if blur:q=cv2.GaussianBlur(q,(0,0),blur)
    a*=1-q[...,3:];a+=q[...,:3]*np.float32(tint[::-1])*L;return a
# ---- the Earth with a wedge cut out; the hole runs along its axis
_day=D.astype(np.float32)[::2,::2]/255;_ck=K.astype(np.float32)[::2,::2]/255
def earth(t,R=.86,cx=0,cy=0,tilt=.42,spin=0,yaw=.62,w=540,h=960):
    y,x=np.mgrid[0:h,0:w].astype(np.float32);x=((x-w/2)/(w/2)-cx)/R;y=-((y-h/2)/(w/2)-cy)/R;r2=x*x+y*y;o=np.zeros((h,w,3),np.float32);g=np.random.default_rng(5);n=420;sx,sy=g.integers(0,w,n),g.integers(0,h,n);o[sy,sx]=(g.random(n)**3*1.1+.08)[:,None];o=cv2.GaussianBlur(o,(0,0),.7)*1.6
    r=np.sqrt(r2);o+=(np.exp(-np.maximum(r-1,0)*17)*(r>1)*.75)[...,None]*np.float32([1.,.62,.25])
    m=r2<1;z=np.sqrt(np.maximum(1-r2,0));ct_a,st_a=math.cos(tilt),math.sin(tilt)   # Y axis = hole, tilted to the viewer
    X,Y,Z=x,y*ct_a+z*st_a,-y*st_a+z*ct_a;dX,dY,dZ=0.,-st_a,-ct_a
    ca,sa=math.cos(yaw),math.sin(yaw);A=X*ca+Z*sa;B=-X*sa+Z*ca;dA,dB=dX*ca+dZ*sa,-dX*sa+dZ*ca   # wedge: A>0 and B>0
    inw=(A>0)&(B>0)&m
    lon=np.arctan2(X,Z)+spin;lat=np.arcsin(np.clip(Y,-1,1));hh,ww=_day.shape[:2];mx=((lon/(2*np.pi)+.5)%1*ww).astype(np.float32);my=((.5-lat/np.pi)*hh).astype(np.float32);d=cv2.remap(_day,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)**1.25*1.5;k_=cv2.remap(_ck,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)[...,None];d=d*(1-k_)+k_*1.15
    li=np.clip(-.45*x+.45*y+.80*z,0,1)[...,None]*1.25+.10;d=d*li+((1-z)**3)[...,None]*np.float32([.9,.5,.2])*.7;o=np.where(m[...,None],d,o)
    tA,tB=np.where(inw,-A/min(dA,-1e-3),9),np.where(inw,-B/min(dB,-1e-3),9);hitA=tA<tB;s=np.minimum(tA,tB);pY=Y+dY*s;q=np.where(hitA,B+dB*s,A+dA*s);rr=np.sqrt(pY**2+q**2)
    lay=np.zeros((h,w,3),np.float32);ED=(1.01,.985,.90,.546,.191);CO=((.20,.26,.34),(.10,.22,.62),(.05,.24,.88),(.10,.62,1.25),(.75,1.25,1.5))
    for e,co in zip(ED,CO):k_=np.clip((e-rr)*w*R*.45+.5,0,1)[...,None];lay=lay*(1-k_)+np.float32(co)*k_
    nz_=_nz(q,pY);lay*=(.80+.45*nz_)[...,None];lay*=np.where(hitA,1.,.78)[...,None];lay+=(np.exp(-rr*rr*9)*.55)[...,None]*np.float32([.35,.75,1.])
    hole=np.clip((.030-abs(q))*w*R*.45+.5,0,1)[...,None];lay=lay*(1-hole)+np.float32([.02,.015,.015])*hole;ed=np.exp(-((abs(q)-.036)/.010)**2)[...,None];lay+=ed*np.float32([.35,.75,1.])*.5
    o=np.where((inw&(rr<1.01))[...,None],lay,o);pt=lambda d_:(w/2+(cx)*w/2,h/2+(cy-R*d_*ct_a)*w/2)   # screen point on the axis, d_ from +1 (top) to -1
    return cv2.resize(o.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),lambda d_:tuple(2*v_ for v_ in pt(d_))
_N=cv2.GaussianBlur(np.random.default_rng(8).random((512,512)).astype(np.float32),(0,0),5,borderType=cv2.BORDER_REFLECT);_N=(_N-_N.min())/(_N.max()-_N.min())
def _nz(a,b):return cv2.remap(_N,((a*2+3)*90%511).astype(np.float32),((b*2+3)*90%511).astype(np.float32),cv2.INTER_LINEAR)
def dot(c,x,y,r,t,col='FFD21F'):
    for R_,a in((r*4.5,.30),(r*2.4,.45)):g=C.RadialGradient(x,y,0,x,y,R_);g.add_color_stop_rgba(0,*hx(col,a));g.add_color_stop_rgba(1,*hx(col,0));c.set_source(g);c.arc(x,y,R_,0,7);c.fill()
    c.arc(x,y,r,0,7);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_line_width(r*.35);c.set_source_rgba(*hx(col));c.stroke()
def debris(c,t,seed,n,col,sp=1.,up=1,a=.9):
    """rocks and sparks that rush past, from the vanishing point outwards"""
    g=np.random.default_rng(seed)
    for i in range(n):
        an=g.random()*6.283;ph=g.random();q=(ph+t*sp*(.5+g.random()*.7))%1;q=q if up>0 else 1-q;d=40+1300*q**2.6;s=(2+10*g.random())*q**1.6*1.6+1;x,y=540+math.cos(an)*d,880+math.sin(an)*d;L_=s*(1+5*q*sp)
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(s);c.set_source_rgba(*hx(col,a*cl(q*4)));c.move_to(x,y);c.line_to(x+math.cos(an)*L_,y+math.sin(an)*L_);c.stroke()
KEY={'BOTTOM.','IN.','CAR.','LAVA.','GRAVITY.','STOP.','SKY!','FOREVER.','CALL?','AIR,','BURN'}
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.45):continue
        if ch[0][3]=='h1':return
        ws=[w[2].upper().rstrip(',') for w in ch];sz=132;c.select_font_face('Anton');c.set_font_size(sz);wd=[c.text_extents(w)[4] for w in ws];sp=32;tot=sum(wd)+sp*(len(ws)-1);sc=min(1.15 if len(ws)<3 else 1,900/tot);k=.86+.14*back((t-ch[0][0]+.04)/.15)
        c.save();c.translate(540,1490);c.scale(k*sc,k*sc);x=-tot/2
        for w,o_,(a,b,*_),d in zip(ws,ch,ch,wd):
            ky=o_[2].upper() in KEY;on=a-.03<=t<b+.02 or(t>=b and ky);al=1 if t>a-.12 else .4;c.move_to(x,0);c.text_path(w);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.92*al);c.set_line_width(18);c.stroke_preserve();c.set_source_rgba(*hx(('FF5A2B' if ky else 'FFD21F') if on else 'FFFFFF',al));c.fill();x+=d+sp
        c.restore();return
def hud(c,t,t0,big,small,col='FFD21F'):
    k=back((t-t0)/.2);ct_(c,big,330,215,'FFFFFF',k=k,w=900);ct_(c,small,440,74,col,a=cl((t-t0-.15)/.15),st=.16,w=900)
def track(c,d):
    """thin map of the fall on the right edge: START, CENTRE, OTHER SIDE"""
    x,y0,y1=1012,620,1120;c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(16);c.set_source_rgba(0,0,0,.6);c.move_to(x,y0);c.line_to(x,y1);c.stroke();g=C.LinearGradient(0,y0,0,y1)
    for o_,k in((0,'4FB6FF'),(.25,'FF7A2B'),(.5,'FFF0A0'),(.75,'FF7A2B'),(1,'4FB6FF')):g.add_color_stop_rgb(o_,*hx(k)[:3])
    c.set_source(g);c.set_line_width(8);c.move_to(x,y0);c.line_to(x,y1);c.stroke();dot(c,x,lp(y0,y1,d),15,0)
s_=lambda k:S[k][0]
C1=s_('a1')-.06;C2=wt('and','a1')-.10;C3=s_('p1')-.12;C4=s_('s1')-.18;C5=wt('racing','s1')-.55;C6=s_('s2')-.15;C7=wt('rock','s2')-.20;C8=s_('s3')-.15;C9=wt('centre','s3')-.12;C10=wt('but','s3')-.12;C11=s_('s4')-.15;C12=wt('sky','s4')-.12;C13=wt('other','s4')-.15;C14=s_('t1')-.14;C15=wt('then','t1')-.10;C16=s_('t2')-.14;C17=s_('q1')-.15;C18=VO-.10
C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18=map(float,(C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18))
CUT=[C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18];HIT=(C2,C4,C6,C8,C9,C12,C15,C17)
WB=(1,.62,.34)
def frame(t):
    ov=[];sh=0;ex=1.0;w1=lambda f,a:math.sin(t*f)*a
    if t<C1:      # hook: his face, the hole rushing under him
        u=t;a=tun(t,.1,.1,u*5,.02,.05,.5+u*.35,.75,heat=.42,st=.8,lamp=.9);a=man(a,'man',540+w1(9,8),1000-u*20,1.16-.10*u,.05*math.sin(t*3)-.03,1.05);sh=9*math.exp(-u*3)+3
        def o(c):debris(c,t,1,40,'C9A080',1.1);q=back(u/.13+.55);ct_(c,'NO BOTTOM',330,300,'FFD21F',k=lp(1.3,1,q),w=960)
        ov.append(o)
    elif t<C2:    # the planet, cut open
        u=t-C1;a,pt=earth(t,R=lp(.80,.90,ei(u/1.8)),cy=.02,yaw=.62+.10*u,spin=.4+u*.12)
        def o(c):
            q=ei((u-.15)/(C2-C1-.4));x0,y0=pt(1);x1,y1=pt(-1);y=lp(y0,y1,q);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(12);c.set_source_rgba(1,.85,.2,.95);c.move_to(x0,y0-40);c.line_to(x0,y);c.stroke();dot(c,x0,y,17,t);ct_(c,'12,700 KM DEEP',330,130,'FFFFFF',k=back(u/.2),w=940)
        ov.append(o)
    elif t<C3:    # he drops into the hole
        u=t-C2;h=lp(2.6,3.1,u);a=tun(t,.05*u,0,0,.0,.02,.15+.10*u,1.0,h=h,sun=1.25,lamp=.12);q=ei(u/(C3-C2));a=man(a,'man',540+30*q,930+20*q,lp(.62,.10,q**.75),lp(-.3,.5,q),lp(1.1,.35,q**2));sh=5*math.exp(-u*3)
    elif t<C4:    # the rules: no air, no burning
        u=t-C3;a=tun(t,-.15,.1,u*7+20,-.03,.05,-.6-u*.25,.8,heat=.10,st=.7,lamp=1.3);a=man(a,'man',540,960+w1(4,10),1.16+.03*u,.09+.04*math.sin(t*2.4),1.05)
        def o(c):
            debris(c,t,4,30,'D8B48C',1.);ta=wt('air','p1');tb=wt('burn','p1')
            for x,tx,tt in((290,'NO AIR',ta),(790,'NO BURNS',tb)):
                if t>tt-.1:ct_(c,tx,330,120,'7FE0FF',x=x,k=back((t-tt+.1)/.18),w=440)
        ov.append(o)
    elif t<C6:    # stage 1
        u=t-C4;z=u*16+40
        if t<C5:a=tun(t,.2,-.1,z,.05,.05,.3+u*.3,.62,st=.5,lamp=1.5);a=man(a,'man',540+w1(5,30),1000,.46,.5+u*.8,.95)
        else:v=t-C5;a=tun(t,-.35,.2,z,.10,-.06,-.4-v*.5,.50,st=.32,lamp=1.7);a=man(a,'man',520,1040-v*60,.72+.10*v,-.25-v*.25,1.);sh=5
        ov.append(lambda c:(debris(c,t,5,70,'E8D2B0',2.2),hud(c,t,C4,'10 SECONDS','350 KM/H'),track(c,.012)))
    elif t<C8:    # stage 2
        u=t-C6;z=u*13+90
        if t<C7:a=tun(t,.15,.2,z,.0,.04,.8+u*.3,.60,heat=lp(.55,.75,u),st=.5,lamp=.7);a=man(a,'hot',540,1010,.40+.08*u,-.4+u*.7,1.1,WB)
        else:v=t-C7;a=tun(t,-.2,.0,z,-.05,.07,-.2-v*.35,.85,heat=.95,st=.55,lamp=.5);a=man(a,'hot',540+w1(7,10),960-v*20,1.14+.05*v,-.07+.04*math.sin(t*3),1.15);sh=4
        ov.append(lambda c:(debris(c,t,6,90,'FFB04A',1.7),hud(c,t,C6,'10 MINUTES','1,700 KM DOWN','FF8A3C'),track(c,.14)))
    elif t<C11:   # stage 3, the centre
        u=t-C8;v=t-C9;tr=lp(.40,.5,cl(u/(C9-C8)))
        if t<C9:a=tun(t,.1,.1,u*18+150,0,.04,-1.-u*.4,.55,heat=1.05,core=lp(.2,.7,cl(u/.9)),st=.4,lamp=.4);a=man(a,'hot',540,1000,.34,.9+u*.6,1.1);sh=4
        elif t<C10:a=tun(t,0,.0,v*2.2+300,.0,.02,.5+v*.14,.70,heat=.80,core=1.,st=.9,lamp=.4);ex=.86;a=man(a,'hot',540+w1(1.6,22),990+w1(2.1,16),.60,-.5+v*.55,1.1)
        else:
            v2=t-C10;tr=lp(.5,.62,cl(v2/(C11-C10)));a,pt=earth(t,R=1.30+.05*v2,cy=.0,yaw=.70+.05*v2,spin=.7);sh=3
        def o(c):
            if t>=C10:
                x,y0=pt(.10);y=lp(y0,pt(-.80)[1],ei((t-C10)/(C11-C10)*.95));g=C.LinearGradient(0,y-420,0,y);g.add_color_stop_rgba(0,1,.85,.2,0);g.add_color_stop_rgba(1,1,.9,.4,.95);c.set_source(g);c.rectangle(x-10,y-420,20,420);c.fill();dot(c,x,y,24,t);ct_(c,'28,000 KM/H',330,190,'FFD21F',k=back((t-C10)/.2),w=940);return
            debris(c,t,7,70 if t<C9 else 34,'FFF0C0',1.9 if t<C9 else .18);hud(c,t,C8,'19 MINUTES','THE CENTRE OF THE EARTH','FFD21F') if t<wt('zero','s3')-.1 else hud(c,t,wt('zero','s3')-.1,'0 GRAVITY','THE CENTRE OF THE EARTH');track(c,tr)
        ov.append(o)
    elif t<C14:   # stage 4, the other side
        u=t-C11
        if t<C12:d=lp(16,7,u/(C12-C11));a=tun(t,.1,.1,u*9+500,0,.02,.3+u*.2,.95,ex=d,st=.7,lamp=.8);a=man(a,'man',540,1030,.42,-.2-u*.3,.8)
        elif t<C13:v=t-C12;d=lp(5.,.9,ei(v/(C13-C12+.1)));a=tun(t,.1,.1,u*9+500,0,.02,.6+u*.2,.95,ex=d,st=.8,lamp=.9);a=man(a,'man',540,960,.55+.2*v,.1,1.05);sh=4
        else:v=t-C13;q=eo(v/(C14-C13));a=tun(t,.0,.0,0,.0,.03,-.25+.08*v,1.0,h=lp(2.0,3.2,q),sun=1.35,lamp=.1);a=man(a,'man',540,900+20*q,lp(.16,.80,q),lp(-.6,.05,q),1.12)
        ov.append(lambda c:(debris(c,t,8,40,'BFE4FF',1.) if t<C13 else 0,hud(c,t,C11,'38 MINUTES','THE OTHER SIDE','7FE0FF'),track(c,.97 if t<C13 else 1.)))
    elif t<C16:   # the twist: he hangs, then drops back
        u=t-C14
        if t<C15:a=tun(t,0,0,0,0,.03,-.10,1.0,h=3.2,sun=1.35,lamp=.1);a=man(a,'man',540,920-10*u,.80+.02*u,.04*math.sin(t*2),1.12);ov.append(lambda c:ct_(c,'0 KM/H',330,240,'FFFFFF',k=back(u/.2)))
        else:v=t-C15;q=(cl(v/(C16-C15-.05)))**1.6;a=tun(t,0,0,0,0,.03,-.10+.3*q,1.0,h=3.2,sun=1.3,lamp=.1);a=man(a,'man',540,920+20*q,lp(.82,.06,q**.6),lp(.05,1.3,q),lp(1.12,.3,q**2));sh=7*math.exp(-v*3)
    elif t<C17:   # forever: the dot swings through the planet
        u=t-C16;a,pt=earth(t,R=.86,yaw=.66,spin=.9+u*.2)
        def o(c):
            ph=u*(4.6+1.0*u);y=math.cos(ph)
            for k in range(14,0,-1):x_,y_=pt(math.cos(ph-k*.05));c.arc(x_,y_,14*(1-k/15),0,7);c.set_source_rgba(1,.82,.12,.7*(1-k/15));c.fill()
            dot(c,*pt(y),22,t);ct_(c,'EVERY 76 MINUTES',330,130,'FFD21F',k=back(u/.2),w=940)
        ov.append(o)
    elif t<C18:   # the question, to his face
        u=t-C17;a=tun(t,.05,.1,u*3+20,0,.05,.4+u*.12,.8,heat=.55,st=.8,lamp=1.);a=man(a,'man',540+w1(2,8),965,1.14+.05*u,-.06+.04*math.sin(t*2),1.08);ov.append(lambda c:(debris(c,t,9,40,'FFC080',.6),ct_(c,'TAG THEM',330,230,'FFD21F',k=back((t-wt('who','q1')+.05)/.2)) if t>wt('who','q1')-.05 else 0))
    else:         # end card
        u=t-C18;a,pt=earth(t,R=.70,cy=.08,yaw=.72,spin=1.2+u*.1);a*=.55
        def o(c):dot(c,*pt(math.cos(u*3.2)),18,t);k=back(u/.2);ct_(c,'WHO DO YOU CALL?',400,140,'FFD21F',k=k,w=940);ct_(c,'Our movie 3:03 AM:',1530,62,'FFFFFF',f='P',a=cl(u/.2),st=.16);ct_(c,'new part every morning',1612,62,'FFFFFF',f='P',a=cl(u/.2),st=.16)
        ov.append(o)
    f=np.ascontiguousarray(post(a,ex*1.0,int(t*FPS),.016,.30,.34));c=C.Context(surf(f))
    if sh>.4:
        del c;p=t*21;q=np.random.default_rng(int(t*FPS));dx,dy=sh*(math.sin(p)+.5*q.uniform(-1,1)),sh*(math.cos(p*1.3)+.5*q.uniform(-1,1));z=1+sh/240;f=np.ascontiguousarray(cv2.warpAffine(f,np.float32([[z,0,dx+540*(1-z)],[0,z,dy+960*(1-z)]]),(W,H),borderMode=cv2.BORDER_REFLECT));c=C.Context(surf(f))
    for o in ov:o(c)
    if t<C18:caps(c,t)
    del c;f=f[...,:3];b=max([-9]+[x for x in CUT if x<=t])
    if b in HIT and t-b<.12:f=cv2.addWeighted(f,1,np.full_like(f,255),.42*(1-(t-b)/.12),0)
    if t>END-.2:f=cv2.convertScaleAbs(f,alpha=cl((END-t)/.2))
    return cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
if __name__=='__main__':
    if sys.argv[1]=='still':
        fs=[cv2.resize(frame(float(x)),(300,533),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];n=9;fs+=[fs[0]*0]*(-len(fs)%n);cv2.imwrite('sheet.jpg',np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)])[...,::-1],[1,88])
    elif sys.argv[1]=='cuts':print(END,[round(float(x),2) for x in CUT])
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset veryfast -threads 2 -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f/FPS).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
