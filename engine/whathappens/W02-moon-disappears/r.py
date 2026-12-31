from core import *
import cairocffi as C,math,sys,subprocess,os
from tl import S,CH,END,VO,wt
W,H,FPS=1080,1920,30
cl=lambda x:max(0.,min(1.,x));eo=lambda x:1-(1-cl(x))**3;ei=lambda x:cl(x)**2*(3-2*cl(x));lp=lambda a,b,k:a+(b-a)*k;back=lambda x:1+2.2*(cl(x)-1)**3+1.2*(cl(x)-1)**2
hx=lambda s,a=1:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))+(a,)
def surf(a):return C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_RGB24,W,H)
def pop(c):c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD)
def ct_(c,t,y,s,col='FFFFFF',a=1,x=540,k=1,f='Anton',st=.13,w=None):
    c.save();c.translate(x,y);c.scale(k,k);c.select_font_face('Anton') if f=='Anton' else pop(c);c.set_font_size(s);ww=c.text_extents(t)[4]
    if w and ww>w:s*=w/ww;c.set_font_size(s);ww=c.text_extents(t)[4]
    c.move_to(-ww/2,0);c.text_path(t);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.92*a);c.set_line_width(s*st);c.stroke_preserve();c.set_source_rgba(*hx(col,a));c.fill();c.restore()
_m={}
def man(a,n,x,y,s,rot=0,L=1.,tint=(1,1,1),blur=0):
    """paste the rendered man (premultiplied) on a float BGR frame; s=1 fills the width"""
    a=a.astype(np.float32)
    if n not in _m:
        q=cv2.imread(f'img/{n}.png',-1).astype(np.float32)/255;q[...,:3]=q[...,:3]**np.float32([2.15,1.95,1.75])*1.0
        q[...,:3]*=q[...,3:];_m[n]=[q]+[cv2.resize(q,None,fx=.5**i,fy=.5**i,interpolation=cv2.INTER_AREA) for i in(1,2,3)]
    lv=min(3,max(0,int(math.log2(max(1,_m[n][0].shape[1]/(W*s))))));q=_m[n][lv];hh,ww=q.shape[:2];k=W*s/ww;c_,s_=math.cos(rot)*k,math.sin(rot)*k;M=np.float32([[c_,-s_,x-(c_*ww/2-s_*hh*.42)],[s_,c_,y-(s_*ww/2+c_*hh*.42)]])
    q=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_LINEAR)
    if blur:q=cv2.GaussianBlur(q,(0,0),blur)
    a*=1-q[...,3:];a+=q[...,:3]*np.float32(tint[::-1])*L;return a

def dot(c,x,y,r,t,col='FFD21F'):
    for R_,a in((r*4.5,.30),(r*2.4,.45)):g=C.RadialGradient(x,y,0,x,y,R_);g.add_color_stop_rgba(0,*hx(col,a));g.add_color_stop_rgba(1,*hx(col,0));c.set_source(g);c.arc(x,y,R_,0,7);c.fill()
    c.arc(x,y,r,0,7);c.set_source_rgb(1,1,1);c.fill_preserve();c.set_line_width(r*.35);c.set_source_rgba(*hx(col));c.stroke()
KEY={'SNAPS!','TONIGHT.','NIGHT.','HALF.','WAY.','TIP.','BEGIN.','TWIST.','LEAVING.','GROW!','ONE.','MOON,','STARS?','TOMORROW.','SOON.','YEARS.'}
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.45):continue
        if ch[0][3]=='h1':return
        ws=[w[2].upper().rstrip(',') for w in ch];sz=132;c.select_font_face('Anton');c.set_font_size(sz);wd=[c.text_extents(w)[4] for w in ws];sp=32;tot=sum(wd)+sp*(len(ws)-1);sc=min(1.15 if len(ws)<3 else 1,900/tot);k=.86+.14*back((t-ch[0][0]+.04)/.15)
        c.save();c.translate(540,1190 if C4<=t<C5 or C7<=t<C8 or t>=C17 else 1500);c.scale(k*sc,k*sc);x=-tot/2
        for w,o_,(a,b,*_),d in zip(ws,ch,ch,wd):
            ky=o_[2].upper() in KEY;on=a-.03<=t<b+.02 or(t>=b and ky);al=1 if t>a-.12 else .4;c.move_to(x,0);c.text_path(w);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.92*al);c.set_line_width(18);c.stroke_preserve();c.set_source_rgba(*hx(('FF5A2B' if ky else 'FFD21F') if on else 'FFFFFF',al));c.fill();x+=d+sp
        c.restore();return
def hud(c,t,t0,big,small,col='FFD21F'):
    k=back((t-t0)/.2);ct_(c,big,330,215,'FFFFFF',k=k,w=900);ct_(c,small,440,74,col,a=cl((t-t0-.15)/.15),st=.16,w=900)

# ---- the real Moon (NASA LRO map from the globe.gl package), baked as a lit disc
_mo={}
def moonspr(L=(-.25,.2,1.),k=1500):
    if L in _mo:return _mo[L]
    m=cv2.resize(cv2.imread('moonmap.jpg',0),(5600,2800),interpolation=cv2.INTER_AREA).astype(np.float32)/255;b=cv2.GaussianBlur(cv2.resize(cv2.imread('dl/g/package/example/moon-landing-sites/lunar_bumpmap.jpg',0),(5600,2800),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255,(0,0),2.5)
    y,x=np.mgrid[0:k,0:k].astype(np.float32);x=(x-k/2+.5)/(k/2-2);y=-(y-k/2+.5)/(k/2-2);r2=x*x+y*y;z=np.sqrt(np.maximum(1-r2,0));mx=((np.arctan2(x,z)/(2*np.pi)+.5)*5600).astype(np.float32);my=((.5-np.arcsin(np.clip(y,-1,1))/np.pi)*2800).astype(np.float32)
    A=cv2.remap(m,mx,my,cv2.INTER_LINEAR);B=cv2.remap(b,mx,my,cv2.INTER_LINEAR);gx=cv2.Sobel(B,cv2.CV_32F,1,0,ksize=3)*2.2;gy=-cv2.Sobel(B,cv2.CV_32F,0,1,ksize=3)*2.2;l=np.float32(L)/np.linalg.norm(L)
    N=np.stack([x-gx,y-gy,z],-1);N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-6;d=np.clip((N*l).sum(2),0,1)**.62;c=(np.clip(A*1.22-.10,0,1)**1.55*1.9*d)[...,None]*np.float32([1.02,1.,.97])+np.float32([.012,.008,.005]);al=np.clip((1-np.sqrt(r2))*(k/2),0,1)[...,None]
    q=np.concatenate([c*al,al],2).astype(np.float32);_mo[L]=[q]+[cv2.resize(q,None,fx=.5**i,fy=.5**i,interpolation=cv2.INTER_AREA) for i in(1,2,3)];return _mo[L]
_g=np.random.default_rng(3);_dn=sum(cv2.resize(_g.random((s_,s_)).astype(np.float32),(1500,1500),interpolation=cv2.INTER_CUBIC)*w for s_,w in((6,.40),(16,.28),(44,.20),(120,.12)));_gx=np.linspace(0,1,1500,dtype=np.float32);_dn=(_dn-_dn.min())/(_dn.max()-_dn.min())*.62+.38*(.55*_gx[None]+.45*_gx[:,None])
_dn=(_dn-_dn.min())/(_dn.max()-_dn.min());_ds=[_dn]+[cv2.resize(_dn,None,fx=.5**i,fy=.5**i,interpolation=cv2.INTER_AREA) for i in(1,2,3)]
def moon(a,x,y,r,k=0,L=(-.25,.2,1.),br=1.,halo=.5,rot=0):
    """k: 0 whole .. 1 crumbled away, burning at the edge"""
    q=moonspr(L);lv=min(3,max(0,int(math.log2(max(1,750/r)))));q=q[lv];hh=q.shape[0]
    if halo>0 and k<1:
        yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32);d=np.hypot(xx*4-x,yy*4-y)/r;g=(np.exp(-np.maximum(d-1,0)*2.6)*.20+np.exp(-np.maximum(d-1,0)*9)*.22)*halo*br*(1-k)**.7;a+=cv2.resize(g,(W,H))[...,None]*np.float32([1.05,.80,.62])
    if k>=1:return a
    if k>0:
        n=_ds[lv];kk=k*1.12-.05;m=np.clip((n-kk)*28,0,1)[...,None];e=np.exp(-((n-kk)/.028)**2)[...,None]*q[...,3:];q=q*m;q[...,:3]+=e*m*np.float32([2.6,1.7,.9])+e*np.float32([.8,.5,.2])*m
    s=2*r/hh;c_,s_=math.cos(rot)*s,math.sin(rot)*s;M=np.float32([[c_,-s_,x-(c_-s_)*hh/2],[s_,c_,y-(s_+c_)*hh/2]]);q=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_LINEAR);a*=1-q[...,3:];a+=q[...,:3]*br;return a
def dust(c,t,k,x,y,r,n=260,seed=2):
    """moon rock that flies off as it crumbles"""
    g=np.random.default_rng(seed)
    for i in range(n):
        an=g.random()*6.283;d=math.sqrt(g.random())*r;px,py=x+math.cos(an)*d,y+math.sin(an)*d;u=(px-x)/(2*r)+.5;v=(py-y)/(2*r)+.5;b=k-float(_dn[int(cl(v)*1499),int(cl(u)*1499)])*.95;sp=g.random();s=2.5+8*g.random()**3
        if b<0:continue
        q=b*(420+700*sp);an2=an+(g.random()-.5)*1.2;px+=math.cos(an2)*q-b*160;py+=math.sin(an2)*q*.8-b*260;al=cl(1-b*1.15)
        c.set_source_rgba(*hx('FFFFFF' if i%3 else 'A8D4FF',al*.95));c.save();c.translate(px,py);c.rotate(b*9*sp+i);c.rectangle(-s,-s*.7,2*s,1.4*s);c.fill();c.restore()
def bird(c,x,y,s,fl,an,col='04070E',a=1):
    c.save();c.translate(x,y);c.rotate(an);c.scale(s,s);c.set_source_rgba(*hx(col,a));u=math.sin(fl)*.55
    for w in(-1,1):
        c.move_to(0,-.10);c.curve_to(w*.25,-.20-u*.5,w*.45,-.30-u*.7,w*.60,-.22-u*.8);c.curve_to(w*.85,-.10-u*.55,w*1.0,.05-u*.2,w*1.12,.16-u*.05);c.curve_to(w*.85,.02-u*.35,w*.55,.0-u*.45,w*.30,.10-u*.15);c.curve_to(w*.2,.13,w*.1,.14,0,.12);c.close_path();c.fill()
    c.save();c.scale(.085,.34);c.arc(0,.05,1,0,7);c.restore();c.fill();c.move_to(0,.2);c.line_to(-.11,.50);c.line_to(.11,.50);c.close_path();c.fill();c.restore()
def fish(c,x,y,s,t,col,a):
    d=1 if s>0 else -1;s=abs(s);c.save();c.translate(x,y);c.scale(d*s,s);w=.10*math.sin(t*11);g=C.LinearGradient(0,-.28,0,.28);g.add_color_stop_rgba(0,*hx(col,a));g.add_color_stop_rgba(1,*hx('E8FFF8',a));c.set_source(g)
    c.move_to(1,0);c.curve_to(.6,-.34,-.2,-.34,-.75,w*.5);c.line_to(-1.15,-.28+w);c.line_to(-1.02,w);c.line_to(-1.15,.28+w);c.line_to(-.75,w*.5);c.curve_to(-.2,.32,.6,.30,1,0);c.fill();c.arc(.62,-.06,.05,0,7);c.set_source_rgba(0,.05,.1,a);c.fill();c.restore()
def rope(c,x0,y0,x1,y1,t,cut=0,a=1):
    """glowing rope between Earth and Moon; cut>0: snapped, both ends whip back"""
    dx,dy=x1-x0,y1-y0;l=math.hypot(dx,dy);nx,ny=-dy/l,dx/l
    for lo,hi,sg in(((0,.5,1),(1,.5,-1)) if cut>0 else((0,1,1),)):
        hi=lp(lo,hi,1-.85*eo(cut/.45)) if cut>0 else hi
        for wd,al,co in((34,.16,'FFB52E'),(15,.55,'FFC83A'),(6,1,'FFFFFF')):
            for k in range(41):
                u=k/40;p=lp(lo,hi,u);w=(math.sin(p*math.pi)*-46+6*math.sin(p*22-t*16)) if cut<=0 else math.sin(u*9-t*30)*70*u*(1-.5*cl(cut));X_,Y_=x0+dx*p+nx*w,y0+dy*p+ny*w;(c.line_to if k else c.move_to)(X_,Y_)
            c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(wd);c.set_source_rgba(*hx(co,al*a*(cl(1.6-cut*1.3))));c.stroke()
STG=('TONIGHT','TOMORROW','SOON','FAR FUTURE')
def track(c,k,q):
    """small time line under the heading: shows where we are in the story"""
    xs=[165,415,665,915];y=545;c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(16);c.set_source_rgba(0,0,0,.6);c.move_to(xs[0],y);c.line_to(xs[3],y);c.stroke();c.set_line_width(7);c.set_source_rgba(1,1,1,.55);c.move_to(xs[0],y);c.line_to(xs[3],y);c.stroke()
    x=lp(xs[k-1],xs[k],eo(q/.35)) if k else xs[0];c.set_line_width(9);c.set_source_rgba(*hx('FFD21F'));c.move_to(xs[0],y);c.line_to(x,y);c.stroke()
    for i,n in enumerate(STG):c.arc(xs[i],y,11,0,7);c.set_source_rgba(*hx('FFD21F' if i<=k else 'FFFFFF'));c.fill();ct_(c,n,y+58,32,'FFD21F' if i==k else 'FFFFFF',x=xs[i],f='P',st=.24,a=1 if i==k else .8)
    dot(c,x,y,15,0)
s_=lambda k:S[k][0]
C1=wt('disappears','h1')-.04;C2=s_('a1')-.10;C3=wt('now','a1')-.10;C4=s_('s1')-.14;C5=wt('darkest','s1')-.15;C6=wt('every','s1')-.10;C7=s_('s2')-.14;C8=wt('loses','s2')-.15;C9=s_('s3')-.14;C10=wt('could','s3')-.12;C11=s_('s4')-.14;C12=wt('new','s4')-.30;C13=s_('t1')-.14;C14=wt('moon','t1')-.12;C15=wt('about','t1')-.10;C16=s_('q1')-.14;C17=wt('moon','q1')-.22;C18=VO-.10;CS=wt('snaps','a1')-.02;CB=wt('or','q1')-.05
CUT=[C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18];CUT=list(map(float,CUT));C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18=CUT;CS=float(CS);CB=float(CB);HIT=(C1,C4,C7,C9,C11,C13,C16)
def title(c,t):
    for tx,y,s,col,t0 in(('WHAT HAPPENS IF',215,140,'FFFFFF',-1),('THE MOON',420,215,'FFD21F',-1),('DISAPPEARS?',640,215,'FFFFFF',C1)):
        if t>=t0:ct_(c,tx,y,s,col,k=back((t-t0)/.16) if t0>0 else 1,w=960,st=.11)
def tag(c,t,t0,x,y,tx,col='FFD21F',s=84,w=None):ct_(c,tx,y,s,col,x=x,k=back((t-t0)/.18),w=w) if t>t0 else 0
def sea(t,f=1.,hz=-.25,mx=0,my=.6,ml=0,st=0,day=0,cl_=.25,h=1.2,sw=.3,dr=0):return shade('sea',t,[f,hz,mx,my,ml,st,day,cl_,h,sw,dr]).copy()
LS=(-.6,.4,.7)
def frame(t):
    ov=[];sh=0;ex=1.;w1=lambda f,a:math.sin(t*f)*a
    if t<C1:       # HOOK: the giant Moon crumbles in front of her
        q=t/C1;k=.10+.42*q**1.2;r=lp(455,480,q);a=sea(t,1.,-.30,0,.12,1.05*(1-.5*k),.25,cl_=.30,h=1.3);a=moon(a,540,845,r,k,br=1.15,halo=.8);a=man(a,'back',540,1690-30*q,lp(1.42,1.50,q),0,1.25);sh=6*math.exp(-t*4)+1.5;ov.append(lambda c:(dust(c,t,k,540,845,r),title(c,t)))
    elif t<C2:     # her face: the light goes out
        u=t-C1;q=ei((u-.12)/.42);a=sea(t,.8,-.65,-.9,1.0,.9*(1-q),.35+.65*q,cl_=.35)*.8;s=lp(1.42,1.52,u/(C2-C1));y=1030;a=man(a,'dark',560,y,s,0,.85,(.85,.95,1.25))
        if q<1:b=man(a.copy(),'moon',560,y,s,0,1.15);a=b*(1-q)+a*q
        sh=8*math.exp(-u*5);ov.append(lambda c:title(c,t))
    elif t<C4:     # the whole idea in one picture: the rope
        z=eo((t-C2)/(C4-C2));ex_,ey_=330,1290;er=lp(300,325,z);mx_,my_=800,640
        a=shade('orb',t,[(ex_-540)/540,-(ey_-960)/540,er/540,-.40,140+t*5,0,*LS,.8,1.]).copy();cut=t-CS;k=ei((cut-.10)/.75) if cut>0 else 0;px=mx_+(cut*90 if cut>0 else 0);py=my_-(cut*70 if cut>0 else 0);a=moon(a,px,py,128,k,L=LS,br=1.25,halo=.5);sh=14*math.exp(-cut*4) if cut>0 else 9*math.exp(-(t-C2)*5)
        def o(c):
            an=math.atan2(my_-ey_,mx_-ex_);rope(c,ex_+math.cos(an)*er*.98,ey_+math.sin(an)*er*.98,mx_-math.cos(an)*124,my_-math.sin(an)*124,t,max(0,cut));dust(c,t,k,px,py,128,160)
            tag(c,t,wt('moon','a1')-.05,mx_,my_-190,'MOON','FFFFFF',110) if t<CS else 0;tag(c,t,wt('earth','a1')-.05,ex_+40,ey_-er-60,'EARTH','7FE0FF',110)
            if t>CS:ct_(c,'SNAP!',350,260,'FF5A2B',k=back((t-CS)/.16),x=470)
            elif t>wt('rope','a1')-.1:ct_(c,'INVISIBLE PULL',290,120,'FFD21F',k=back((t-wt('rope','a1')+.1)/.16))
        ov.append(o)
    elif t<C7:     # stage 1: darkness
        u=t-C4
        if t<C5:a=sea(t,.9,-.30,0,.6,0,1.15,cl_=.12);a=man(a,'back',540,1660,1.36+.05*u,0,.30,(.55,.75,1.3));ex=1.25;sh=9*math.exp(-u*4)
        elif t<C6:v=t-C5;a=sea(t,.8,-.65,0,.6,0,.9,cl_=.2);a=man(a,'dark',545,935-v*10,1.36+.06*v,0,.80,(.8,.95,1.35));ex=1.0
        else:v=t-C6;a=sea(t+v*6,.8,-.42+.04*v,0,.6,0,1.35,cl_=.08,dr=v*.4);ex=1.4
        def o(c):
            if t<C6:hud(c,t,C4,'TONIGHT','NO MOONLIGHT','7FE0FF')
            else:n=1+int((t-C6)**2*90);ct_(c,f'NIGHT {n}',330,215,'FFFFFF',w=900);ct_(c,'NO MOON',440,74,'7FE0FF',st=.16)
            track(c,0,1)
        ov.append(o)
    elif t<C9:     # stage 2: the tide drops
        u=t-C7
        if t<C8:a=sea(t,1.,-.12+.03*u,0,.6,0,0,1.,.35,h=1.0,sw=.42,dr=u*.2);a=man(a,'back',540,1680,1.38+.05*u,0,1.1,(1.1,1.,.85));sh=9*math.exp(-u*4);ov.append(lambda c:(hud(c,t,C7,'TOMORROW','LOOK AT THE SEA'),track(c,1,u)))
        else:
            v=t-C8;td=float(wt('shrink','s2'))-C8;q=ei((v-.15)/max(.6,td+.35));lev=lp(.22,-.38,q);a=shade('tide',t,[lev,.22,-.38,0,0]).copy();yo=960-.22*540;yn=960-lev*540
            def o(c):
                for i in range(9):r=np.random.default_rng(i+4);fx=(r.random()*1400+(90+70*r.random())*t*(1 if i%2 else -1))%1400-160;fy=max(yn+110,lp(1330,1640,r.random())+12*math.sin(t*3+i));fish(c,fx,fy,(26+22*r.random())*(1 if i%2 else -1),t+i,('2F7F92','E08A3A','3A6FA8')[i%3],.85)
                c.set_dash([34,22]);c.set_line_width(20);c.set_source_rgba(0,0,0,.55);c.move_to(60,yo);c.line_to(1020,yo);c.stroke();c.set_line_width(10);c.set_source_rgba(*hx('FFD21F'));c.move_to(60,yo);c.line_to(1020,yo);c.stroke();c.set_dash([])
                ct_(c,'OLD HIGH TIDE',yo-34,70,'FFD21F',x=710,st=.18)
                if q>.12:
                    c.set_line_width(26);c.set_source_rgba(0,0,0,.8);y2=yn-46;c.move_to(700,yo+30);c.line_to(700,max(yo+31,y2-30));c.stroke();c.set_line_width(16);c.set_source_rgba(1,.35,.17,1);c.move_to(700,yo+30);c.line_to(700,max(yo+31,y2-30));c.stroke();c.move_to(650,y2-44);c.line_to(750,y2-44);c.line_to(700,y2+24);c.close_path();c.fill()
                hud(c,t,C7,'TOMORROW','TIDES SHRINK OVER 50%' if q>.4 else 'LOOK AT THE SEA','FF8A3C' if q>.4 else 'FFD21F');track(c,1,u)
            ov.append(o)
    elif t<C11:    # stage 3: lost birds
        u=t-C9;lost=t>=C10;v=t-C10;a=sea(t,.9,-.55,0,.6,0,1.1,.07,.22,dr=u*.15);ex=1.5;sh=9*math.exp(-u*4) if not lost else 7*math.exp(-v*4)
        def o(c):
            for i in range(34 if not lost else 40):
                r=np.random.default_rng(i+20)
                if not lost:rw=i//2+1;sd=1 if i%2 else -1;x=540+sd*rw*62-20+u*60+10*math.sin(t*3+i);y=880+rw*38-u*70+8*math.sin(t*4+i*2);s=max(34,78-rw*2.4);an=.5+.05*math.sin(t*2+i)
                else:rr=130+430*r.random();w=(2.2+2.4*r.random())*(1 if i%3 else -1);p=r.random()*6.28+v*w;x=540+math.cos(p)*rr*1.05;y=1010+math.sin(p)*rr*.72;s=52+70*r.random();an=p+(math.pi if w>0 else 0)+(0 if w<0 else 0)
                bird(c,x,y,s*1.07,t*(9+4*r.random())+i,an,'BFD8F5',.30);bird(c,x,y,s,t*(9+4*np.random.default_rng(i+20).random())+i,an,'0A1220')
            hud(c,t,C9,'SOON','NO MOON TO FOLLOW','7FE0FF') if not lost else hud(c,t,C10,'LOST','SOME BIRDS USE THE MOON','FF8A3C');track(c,2,u)
        ov.append(o)
    elif t<C13:    # stage 4: tilt, then ice
        u=t-C11
        if t<C12:
            q=cl((u-.55)/(C12-C11-.7));ro=-.41-.62*ei(q)+.10*math.sin(u*7)*(.4+q);R=lp(.60,.66,q);cy_=1080;a=shade('orb',t,[0,-(cy_-960)/540,R,ro,20+u*50,.0,*LS,.8,1.]).copy();sh=9*math.exp(-u*4)
            def o(c):
                r=R*540
                for sg in(1,-1):
                    x0,y0=540-math.sin(ro)*r*sg*-1*-1,cy_-math.cos(ro)*r*sg;x1,y1=540-math.sin(ro)*(r+120)*sg,cy_-math.cos(ro)*(r+120)*sg
                    for wd,co,al in((26,'000000',.6),(14,'FF5A2B',1)):c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(wd);c.set_source_rgba(*hx(co,al));c.move_to(x0,y0);c.line_to(x1,y1);c.stroke()
                rr=r+90;c.set_line_width(9);c.set_source_rgba(*hx('FFD21F',.95));a0,a1=sorted((-math.pi/2+.41,-math.pi/2-ro));c.arc(540,cy_,rr,a0,a1) if a1-a0>.03 else 0;c.stroke()
                hud(c,t,C11,'MILLIONS OF YEARS','EARTH COULD TIP','FF8A3C');track(c,3,u)
        else:
            v=t-C12;q=cl(v/(C13-C12));a=shade('ice',t,[v*1.2,lp(.28,1.02,q**.8),q,3.4,-.16]).copy();sh=5+4*q
            def o(c):
                r=np.random.default_rng(3)
                for i in range(150):
                    s=2+6*r.random()**2;x=(r.random()*1300-v*(260+300*r.random()))%1240-80;y=(r.random()*1920+v*(200+320*r.random()))%1920;c.arc(x,y,s,0,7);c.set_source_rgba(1,1,1,.8*cl(q*1.6)*r.random());c.fill()
                hud(c,t,C12,'NEW ICE AGE?','IT COULD HAPPEN','7FE0FF');track(c,3,u)
        ov.append(o)
    elif t<C16:    # twist: it is leaving already
        u=t-C13
        if t<C14:a=shade('orb',t,[0,-9,.1,0,0,0,*LS,.6,0]).copy();a=moon(a,540,1010,lp(470,540,eo(u/1.)),0,L=(-.8,.35,.6),br=1.3,halo=.4);sh=12*math.exp(-u*4);ov.append(lambda c:ct_(c,'THE TWIST',330,220,'FF5A2B',k=back(u/.2)))
        elif t<C15:
            v=t-C14;q=ei(v/(C15-C14));a=shade('orb',t,[-.42,-.62,.56,-.40,140+v*8,0,*LS,.8,1.]).copy();x,y=lp(610,880,q),lp(900,560,q);r=lp(175,75,q);a=moon(a,x,y,r,0,L=LS,br=1.3,halo=.4)
            def o(c):
                c.set_dash([6,26]);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(10);c.set_source_rgba(*hx('FFD21F',.9));c.move_to(430,1130);c.line_to(x-(r+22)*.63,y+(r+22)*.78);c.stroke();c.set_dash([]);hud(c,t,C14,'ALREADY LEAVING','RIGHT NOW','FF8A3C')
            ov.append(o)
        else:v=t-C15;a=shade('orb',t,[0,-9,.1,0,300,0,*LS,1.,0]).copy();a=moon(a,540,1000,lp(400,300,eo(v/1.6)),0,L=(-.45,.3,.9),br=1.25,halo=.6);sh=8*math.exp(-v*4);ov.append(lambda c:hud(c,t,C15,'3.8 CM','FURTHER EVERY YEAR'))
    elif t<C18:    # the choice
        u=t-C16
        if t<C17:a=sea(t,.8,-.65,0,.6,.0,1.,cl_=.2)*.8;a=man(a,'cam',540,985,1.22+.05*u,.02*math.sin(t*2),.55);sh=9*math.exp(-u*4);ov.append(lambda c:ct_(c,'KEEP ONLY ONE',330,190,'FFD21F',k=back(u/.2),w=940))
        else:
            v=t-C17;b=t>=CB;a=sea(t,1.,-.35,-.5,.35,.95,.10,cl_=.3);a=moon(a,270,770,215,0,br=1.2,halo=.8);d=sea(t,1.,-.35,0,.6,0,1.5,cl_=.05)*1.45;a[:,540:]=d[:,540:];a[:,540:]*=1. if b else .25;a[:,:540]*=.55 if b else 1.;a[:,534:546]=1.2;a=man(a,'back',540,1700,1.40,0,.9)
            ov.append(lambda c:(tag(c,t,C17,270,430,'MOON','FFFFFF',190,440),tag(c,t,CB,810,430,'STARS','7FE0FF',190,440)))
    else:          # end card
        u=t-C18;a=sea(t,1.,-.30,0,.30,.9,.3,cl_=.3)*.75;a=moon(a,540,900,250+10*u,0,br=1.05,halo=.8)
        ov.append(lambda c:(ct_(c,'MOON OR STARS?',400,150,'FFD21F',k=back(u/.2),w=940),ct_(c,'Our movie 3:03 AM:',1530,62,'FFFFFF',f='P',a=cl(u/.2),st=.16),ct_(c,'new part every morning',1612,62,'FFFFFF',f='P',a=cl(u/.2),st=.16)))
    f=np.ascontiguousarray(post(a,ex*1.0,int(t*FPS),.014,.30,.34));c=C.Context(surf(f))
    if sh>.4:
        del c;p_=t*21;q_=np.random.default_rng(int(t*FPS));dx,dy=sh*(math.sin(p_)+.5*q_.uniform(-1,1)),sh*(math.cos(p_*1.3)+.5*q_.uniform(-1,1));z_=1+sh/240;f=np.ascontiguousarray(cv2.warpAffine(f,np.float32([[z_,0,dx+540*(1-z_)],[0,z_,dy+960*(1-z_)]]),(W,H),borderMode=cv2.BORDER_REFLECT));c=C.Context(surf(f))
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
