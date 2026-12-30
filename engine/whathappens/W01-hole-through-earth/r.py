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
def tun(t,cx=0,cy=0,z=0,lx=0,ly=0,roll=0,f=.8,heat=0,ex=0,h=0,st=1,lamp=1,core=0,sun=0,snow=0):
    o=np.zeros((960,540,3),np.float32);p=np.array([cx,cy,z,lx,ly,roll,f,heat,ex,h,st,lamp,core,sun,snow],np.float32);T_.tun(ptr(o),540,960,ct.c_float(t),ptr(p));return cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC)
_m={}
def man(a,n,x,y,s,rot=0,L=1.,tint=(1,1,1),blur=0):
    """paste the rendered man (premultiplied) on a float BGR frame; s=1 fills the width"""
    a=a.astype(np.float32)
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
    o=np.where((inw&(rr<1.01))[...,None],lay,o);pt=lambda d_:(w/2+cx*w/2,h/2+cy*w/2-R*d_*ct_a*w/2)   # screen point on the axis, d_ from +1 (top) to -1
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
KEY={'FALL.','SIDE.','SIDE!','EARTH.','DOWN.','STOP!','IT?','BOTTOM.','IN.','CAR.','LAVA.','GRAVITY.','STOP.','SKY!','FOREVER.','CALL?','AIR,','BURN'}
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
_mini=None
def track(c,d):
    """small cut-open Earth: the glowing dot shows where you are"""
    global _mini
    x,y,R=165,690,118
    if _mini is None:
        e,_=earth(0,R=.92,yaw=.70,spin=.6);k=int(2*R/.92);q=cv2.resize(e[420:1500],(k*2,k*2),interpolation=cv2.INTER_AREA);o=np.zeros((k*2,k*2,4),np.uint8);yy,xx=np.mgrid[0:k*2,0:k*2];al=np.clip((k*.97-np.hypot(xx-k,yy-k))/4,0,1)[...,None];o[...,:3]=np.clip(q*1.05,0,1)**.8*255*al;o[...,3:]=al*255;_mini=(np.ascontiguousarray(o),k)
    o,k=_mini;z=C.ImageSurface.create_for_data(memoryview(o).cast('B'),C.FORMAT_ARGB32,k*2,k*2);c.save();c.translate(x-k/2,y-k/2);c.scale(.5,.5);c.set_source_surface(z,0,0);c.paint();c.restore()
    dot(c,x,y+lp(-R,R,d)*math.cos(.42),13,0);ct_(c,'YOU ARE HERE',y+R+52,34,'FFFFFF',x=x,f='P',st=.2)
s_=lambda k:S[k][0]
C1=wt('through','h1')-.04;C2=s_('a1')-.10;C3=s_('p1')-.14;C4=s_('s1')-.16;C5=wt('racing','s1')-.55;C6=s_('s2')-.16;C7=wt('rock','s2')-.20;C8=s_('s3')-.16;C9=wt('reach','s3')-.12;C10=wt('nothing','s3')-.12;C11=wt('but','s3')-.10;C12=s_('s4')-.14;C13=wt('out','s4')-.12;C14=s_('t1')-.12;C15=wt('so','t1')-.05;C16=s_('t2')-.14;C17=s_('q1')-.15;C18=VO-.10
C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18=map(float,(C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18))
CUT=[C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18];HIT=(C1,C4,C6,C8,C9,C11,C13,C15,C17)
WB=(1,.62,.34)
def tag(c,t,t0,x,y,tx,col='FFD21F',s=84):ct_(c,tx,y,s,col,x=x,k=back((t-t0)/.18)) if t>t0 else 0
def title(c,t):
    """the question, word group by word group, stays up for the whole hook"""
    for tx,y,s,col,t0 in(('WHAT HAPPENS IF',215,140,'FFFFFF',-1),('YOU FALL THROUGH',385,150,'FFFFFF',wt('you','h1')-.06),('THE EARTH?',620,235,'FFD21F',C1)):
        if t>=t0:ct_(c,tx,y,s,col,k=back((t-t0)/.16) if t0>0 else 1,w=1000,st=.11)
def frame(t):
    ov=[];sh=0;ex=1.0;w1=lambda f,a:math.sin(t*f)*a
    if t<C1:      # HOOK: you see him drop into a hole in the ground
        q=cl(t/C1);h=lp(1.6,2.8,q**1.3);a=tun(t,0,-.10,0,.0,.02,.1+.15*q,1.0,h=h,sun=1.3,lamp=.12);a=man(a,'man',540+14*q,1130-130*q,lp(.92,.16,q**.8),lp(-.10,.35,q),lp(1.12,.7,q**2));sh=6*math.exp(-t*4)+2;ov.append(lambda c:title(c,t))
    elif t<C2:    # the whole planet, he goes right through it
        u=t-C1;q=ei(u/(C2-C1-.10));a,pt=earth(t,R=lp(.98,.88,eo(u/.4)),cy=.22,yaw=.68+.06*u,spin=.5+u*.1);p=lp(1.05,-1.12,q);x,y=pt(p);a=man(a,'man',x,y,.115,.3+u*3,1.3);sh=10*math.exp(-u*5)
        def o(c):
            x0,y0=pt(1.05);g=C.LinearGradient(0,y0,0,y);g.add_color_stop_rgba(0,1,.85,.2,0);g.add_color_stop_rgba(1,1,.85,.2,.85);c.set_source(g);c.rectangle(x0-9,y0,18,max(0,y-y0-50));c.fill();title(c,t)
        ov.append(o)
    elif t<C3:    # IN here, OUT there
        u=t-C2;a,pt=earth(t,R=.80,cy=.03,yaw=.74+.06*u,spin=.6+u*.1);x,y=pt(1.30);a=man(a,'man',x,y+w1(6,8),.17,.05*math.sin(t*4),1.25)
        def o(c):
            ti,to=wt('in','a1')-.05,wt('out','a1')-.05;tag(c,t,ti,540,250,'IN HERE','FFD21F',150);x1,y1=pt(-1.06);tag(c,t,to,540,1330,'OUT HERE','7FE0FF',150)
            if t>to:
                q=ei((t-to)/.5);x0,y0=pt(1.);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(16);c.set_source_rgba(1,.85,.2,.95);c.move_to(x0,y0);c.line_to(x0,lp(y0,y1,q));c.stroke();yy_=lp(y0,y1,q);c.move_to(x0-34,yy_-10);c.line_to(x0+34,yy_-10);c.line_to(x0,yy_+40);c.close_path();c.fill()
        ov.append(o)
    elif t<C4:    # the rules
        u=t-C3;a=tun(t,-.15,.1,u*7+20,-.03,.05,-.6-u*.25,.8,heat=.05,st=.7,lamp=1.3);a=man(a,'man',540,960+w1(4,10),1.16+.03*u,.09+.04*math.sin(t*2.4),1.05)
        def o(c):debris(c,t,4,40,'D8B48C',1.2);tag(c,t,wt('air','p1')-.1,290,330,'NO AIR','7FE0FF',125);tag(c,t,wt('heat','p1')-.1,790,330,'NO HEAT','7FE0FF',125)
        ov.append(o)
    elif t<C6:    # stage 1
        u=t-C4;z=u*16+40
        if t<C5:a=tun(t,.2,-.1,z,.05,.05,.3+u*.3,.62,st=.5,lamp=1.5);a=man(a,'man',560+w1(5,30),1010,.46,.5+u*.8,.95);sh=9*math.exp(-u*4)
        else:v=t-C5;a=tun(t,-.35,.2,z,.10,-.06,-.4-v*.5,.50,st=.32,lamp=1.7);a=man(a,'man',560,1040-v*50,.70+.10*v,-.25-v*.25,1.);sh=6
        ov.append(lambda c:(debris(c,t,5,80,'E8D2B0',2.4),hud(c,t,C4,'10 SECONDS','350 KM/H'),track(c,.012)))
    elif t<C8:    # stage 2
        u=t-C6;z=u*13+90
        if t<C7:a=tun(t,.15,.2,z,.0,.04,.8+u*.3,.60,heat=lp(.55,.75,u),st=.5,lamp=.7);a=man(a,'hot',560,1010,.44+.08*u,-.4+u*.7,1.2,WB);sh=9*math.exp(-u*4)
        else:v=t-C7;a=tun(t,-.2,.0,z,-.05,.07,-.2-v*.35,.85,heat=.95,st=.55,lamp=.5);a=man(a,'hot',560+w1(7,10),1000-v*20,1.10+.05*v,-.07+.04*math.sin(t*3),1.25);sh=5
        ov.append(lambda c:(debris(c,t,6,90,'FFB04A',1.7),hud(c,t,C6,'10 MINUTES','HOTTER THAN LAVA','FF8A3C'),track(c,.14)))
    elif t<C12:   # stage 3: the centre
        u=t-C8
        if t<C9:a=tun(t,.1,.1,u*18+150,0,.04,-1.-u*.4,.55,heat=1.05,core=lp(.2,.7,cl(u/.9)),st=.4,lamp=.4);a=man(a,'hot',540,1000,.42,.9+u*.6,1.2);sh=9*math.exp(-u*4)+2;ov.append(lambda c:(debris(c,t,7,70,'FFF0C0',1.9),hud(c,t,C8,'19 MINUTES','ALMOST AT THE CENTRE'),track(c,.44)))
        elif t<C10:
            v=t-C9;a,pt=earth(t,R=lp(.80,1.18,eo(v/(C10-C9))),cy=.10,yaw=.70+.05*v,spin=.7);x,y=pt(lp(.5,0,eo(v/.7)));a=man(a,'man',x,y,.17,-.4+v*.9,1.4);sh=8*math.exp(-v*4)
            def o(c):hud(c,t,C9-.5,'19 MINUTES','THE CENTRE OF THE EARTH');c.set_line_width(9);c.set_source_rgba(1,1,1,.9);c.arc(x,y,150+8*math.sin(t*9),0,7);c.stroke()
            ov.append(o)
        elif t<C11:v=t-C10;a=tun(t,0,.0,v*2.2+300,.0,.02,.5+v*.14,.70,heat=.80,core=.8,st=.9,lamp=.4);ex=.80;a=man(a,'hot',560+w1(1.6,22),970+w1(2.1,16),.66,-.5+v*.55,1.2);ov.append(lambda c:(debris(c,t,7,34,'FFF0C0',.18),hud(c,t,C10,'0 GRAVITY','NOTHING PULLS YOU'),track(c,.5)))
        else:v=t-C11;a=tun(t,.1,-.1,v*20+400,0,.04,.6+v*.5,.52,heat=.85,core=.25,st=.35,lamp=.4);a=man(a,'hot',560+w1(9,14),990,.60+.12*v,.25-v*.3,1.2);sh=8;ov.append(lambda c:(debris(c,t,12,110,'FFE0A0',2.8),hud(c,t,C11,'28,000 KM/H','TOO FAST TO STOP','FF8A3C'),track(c,.56)))
    elif t<C14:   # stage 4: out of the other side (snow, so it is clearly another place)
        u=t-C12
        if t<C13:d=lp(9,1.1,(u/(C13-C12+.05))**.8);a=tun(t,.1,.1,u*9+500,0,.02,.3+u*.3,.95,ex=d,st=.7,lamp=.9);a=man(a,'man',560,1000,.44+.2*u,-.2+u*.3,1.);sh=4;ov.append(lambda c:(debris(c,t,8,60,'BFE4FF',1.6),hud(c,t,C12,'38 MINUTES','I CAN SEE SKY!','7FE0FF'),track(c,.95)))
        else:v=t-C13;q=eo(v/1.0);a=tun(t,.0,.0,0,.0,.03,-.25+.08*v,1.0,h=lp(1.7,3.0,q),sun=1.3,lamp=.1,snow=1);a=man(a,'man',540,940+20*q,lp(.14,.86,q),lp(-.8,.05,q),1.12);sh=10*math.exp(-v*4);ov.append(lambda c:(debris(c,t,13,60,'FFFFFF',1.2) if v<.7 else 0,hud(c,t,C13,'OTHER SIDE!','38 MINUTES','7FE0FF')))
    elif t<C16:   # twist
        u=t-C14
        if t<C15:a=tun(t,0,0,0,0,.03,-.10,1.0,h=3.0,sun=1.3,lamp=.1,snow=1);a=man(a,'man',540,960-10*u,.86+.05*u,.05*math.sin(t*2.5),1.12);ov.append(lambda c:hud(c,t,C14,'YOU STOP...','FOR ONE SECOND','FFFFFF'))
        else:v=t-C15;q=(cl(v/(C16-C15-.05)))**1.5;a=tun(t,0,0,0,0,.03,-.10+.3*q,1.0,h=3.0,sun=1.25,lamp=.1,snow=1);a=man(a,'man',540,960-20*q,lp(.88,.06,q**.6),lp(.05,1.3,q),lp(1.12,.3,q**2));sh=10*math.exp(-v*3);ov.append(lambda c:ct_(c,'NOOOO!',330,240,'FF5A2B',k=back(v/.2)))
    elif t<C17:   # forever
        u=t-C16;a,pt=earth(t,R=.86,cy=.05,yaw=.66,spin=.9+u*.2);ph=math.pi+u*(3.6+.9*u);x,y=pt(1.06*math.cos(ph));a=man(a,'man',x,y,.16,u*3,1.35)
        def o(c):
            for k in range(16,2,-1):x_,y_=pt(1.06*math.cos(ph-k*.05));c.arc(x_,y_,15*(1-k/17),0,7);c.set_source_rgba(1,.82,.12,.75*(1-k/17));c.fill()
            t0=wt('forever','t2')-.05;hud(c,t,C16,'BACK AND FORTH','EVERY 76 MINUTES') if t<t0 else ct_(c,'FOREVER',350,250,'FF5A2B',k=back((t-t0)/.2),w=960)
        ov.append(o)
    elif t<C18:   # the question, to his face
        u=t-C17;a=tun(t,.05,.1,u*3+20,0,.05,.4+u*.12,.8,heat=.45,st=.8,lamp=1.);a=man(a,'man',540+w1(2,8),965,1.14+.05*u,-.06+.04*math.sin(t*2),1.08);ov.append(lambda c:(debris(c,t,9,40,'FFC080',.6),tag(c,t,wt('who','q1')-.05,540,340,'TAG THEM','FFD21F',220)))
    else:         # end card
        u=t-C18;a,pt=earth(t,R=.70,cy=.08,yaw=.72,spin=1.2+u*.1);a*=.6;x,y=pt(1.06*math.cos(u*3.2));a=man(a,'man',x,y,.13,u*3,1.2)
        def o(c):k=back(u/.2);ct_(c,'WHO SAVES YOU?',400,150,'FFD21F',k=k,w=940);ct_(c,'Our movie 3:03 AM:',1530,62,'FFFFFF',f='P',a=cl(u/.2),st=.16);ct_(c,'new part every morning',1612,62,'FFFFFF',f='P',a=cl(u/.2),st=.16)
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
