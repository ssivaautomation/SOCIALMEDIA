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
KEY={'JUMP.','WIND.','SOUND.','FALLING.','SOUND!','SPIN.','OUT.','DEGREES.','COLD.','TWIST.','GO!','JUMP?','YES,','NEVER?','HERE!','HERE.'}
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.45):continue
        if ch[0][3]=='h1':return
        ws=[w[2].upper().rstrip(',') for w in ch];sz=132;c.select_font_face('Anton');c.set_font_size(sz);wd=[c.text_extents(w)[4] for w in ws];sp=32;tot=sum(wd)+sp*(len(ws)-1);sc=min(1.15 if len(ws)<3 else 1,900/tot);k=.86+.14*back((t-ch[0][0]+.04)/.15)
        c.save();c.translate(540,1650 if C2<=t<C3 else 1500);c.scale(k*sc,k*sc);x=-tot/2
        for w,o_,(a,b,*_),d in zip(ws,ch,ch,wd):
            ky=o_[2].upper() in KEY;on=a-.03<=t<b+.02 or(t>=b and ky);al=1 if t>a-.12 else .4;c.move_to(x,0);c.text_path(w);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.92*al);c.set_line_width(18);c.stroke_preserve();c.set_source_rgba(*hx(('FF5A2B' if ky else 'FFD21F') if on else 'FFFFFF',al));c.fill();x+=d+sp
        c.restore();return
def hud(c,t,t0,big,small,col='FFD21F'):
    k=back((t-t0)/.2);ct_(c,big,330,215,'FFFFFF',k=k,w=900);ct_(c,small,440,74,col,a=cl((t-t0-.15)/.15),st=.16,w=900)

def debris(c,t,seed,n,col,sp=1.,up=1,a=.9):
    """rocks and sparks that rush past, from the vanishing point outwards"""
    g=np.random.default_rng(seed)
    for i in range(n):
        an=g.random()*6.283;ph=g.random();q=(ph+t*sp*(.5+g.random()*.7))%1;q=q if up>0 else 1-q;d=40+1300*q**2.6;s=(2+10*g.random())*q**1.6*1.6+1;x,y=540+math.cos(an)*d,880+math.sin(an)*d;L_=s*(1+5*q*sp)
        c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(s);c.set_source_rgba(*hx(col,a*cl(q*4)));c.move_to(x,y);c.line_to(x+math.cos(an)*L_,y+math.sin(an)*L_);c.stroke()

def fall(alt,pitch,roll=0,f=.6,R=1400,e=0,n=0,cl_=.3,turn=0,sun=0,st=1,sd=2.6,su=.5,t=0):
    st=.55*cl((alt-15)/18);return shade('fall',t,[alt,pitch,roll,f,R,e,n,cl_,turn,sun,st,sd,su]).copy()
_g=np.random.default_rng(3);_nz=sum(cv2.resize(_g.random((s*2,s)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*w for s,w in((3,.42),(8,.28),(20,.17),(60,.09),(160,.06)));_nz=(_nz-_nz.min())/(_nz.max()-_nz.min());_ic=sum(cv2.resize(_g.random((s*2,s)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)*w for s,w in((90,.5),(270,.5)))
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);_rr=np.hypot((_xx-540)/540,(_yy-960)/960)
def fog(a,k,t,sp=1.2):
    """cloud that rushes at the camera; k 0..1"""
    if k<=0:return a
    for o in(0,.5):
        q=(t*sp+o)%1;z=1+2.2*q**1.5;M=np.float32([[z,0,540*(1-z)],[0,z,960*(1-z)]]);n=cv2.warpAffine(_nz,M,(W,H),borderMode=cv2.BORDER_REFLECT);m=np.clip((n-.62+.42*k)*3.4,0,1)*math.sin(q*math.pi)*min(1,k*1.3);m=m[...,None]*.95;a=a*(1-m)+m*np.float32([1.02,.96,.92])*(.72+.5*n[...,None])
    return a
def frost(a,k):
    m=np.clip((_rr*1.02+(_nz-.5)*.55-lp(1.25,.62,k))*3.2,0,1)[...,None];tx=(.55+.9*_ic)[...,None];return a*(1-m*.85)+m*.85*tx*np.float32([1.05,.86,.70])
def dark(a,k):return a*np.clip(1-np.clip((_rr-lp(1.3,-.35,k))*2.2,0,1)*.97,0,1)[...,None]
def alti(c,km,lab=True):
    """height scale on the left: shows where we are in the fall"""
    x=92;y0,y1=560,1290;c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(22);c.set_source_rgba(0,0,0,.6);c.move_to(x,y0);c.line_to(x,y1);c.stroke();y=lp(y1,y0,km/39);c.set_line_width(9);c.set_source_rgba(1,1,1,.6);c.move_to(x,y0);c.line_to(x,y1);c.stroke();c.set_source_rgba(*hx('FFD21F'));c.move_to(x,y0);c.line_to(x,y);c.stroke()
    for k in(39,30,20,10,0):yy=lp(y1,y0,k/39);c.set_line_width(7);c.set_source_rgba(1,1,1,.9);c.move_to(x-20,yy);c.line_to(x+20,yy);c.stroke()
    ct_(c,'GROUND',y1+52,30,'FFFFFF',x=x+8,f='P',st=.24);dot(c,x,y,17,0);ct_(c,f'{km:.0f} KM',y+20,56,'FFD21F',x=x+112,st=.2)
def speed(c,v,col='FFFFFF',y=440):ct_(c,f'{v:,.0f} KM/H',y,84,col,st=.16)
def chute(c,x,y,w,op=1,sway=0):
    """orange and white parachute; y = bottom edge"""
    c.save();c.translate(x,y);c.rotate(sway);w*=op;h=w*.44;n=9;X=[-w/2*math.cos(math.pi*i/n) for i in range(n+1)];yb=lambda u:-.10*w*(1-(2*u/w)**2)*-.55
    c.set_source_rgba(.93,.93,.95,.85);c.set_line_width(3)
    for i in range(n+1):c.move_to(X[i],yb(X[i]));c.line_to((-1 if X[i]<0 else 1)*w*.045,w*.80);c.stroke()
    for i in range(n):
        a,b=X[i],X[i+1];g=C.LinearGradient(a,-h,b,0);o_=i%2;q=.62+.38*math.sin(math.pi*(i+.9)/n);m_=(a+b)/2;c1=(1.0*q,.40*q,.06*q) if not o_ else (.97*q,.97*q,1.0*q);g.add_color_stop_rgb(0,*[min(1,z*1.08) for z in c1]);g.add_color_stop_rgb(.55,*c1);g.add_color_stop_rgb(1,*[z*.72 for z in c1]);c.set_source(g)
        c.move_to(a,yb(a));c.curve_to(a*1.04,-h*.55,a*.72,-h*.98,0,-h);c.curve_to(b*.72,-h*.98,b*1.04,-h*.55,b,yb(b));c.curve_to(b*.97+m_*.03,yb(m_)-w*.030,a*.97+m_*.03,yb(m_)-w*.030,a,yb(a));c.close_path();c.fill_preserve();c.set_line_width(2);c.set_source_rgba(.25,.10,.03,.45);c.stroke()
    c.restore()
def plane(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(.95,.97,1);c.move_to(1.05,.02);c.curve_to(.95,-.10,.8,-.12,.6,-.12);c.line_to(-.75,-.10);c.line_to(-1.0,-.42);c.line_to(-1.14,-.42);c.line_to(-1.05,-.03);c.curve_to(-.7,.10,.4,.14,.7,.11);c.curve_to(.9,.10,1.0,.08,1.05,.02);c.fill();c.set_source_rgb(.62,.70,.80);c.move_to(.22,.02);c.line_to(-.42,.40);c.line_to(-.58,.40);c.line_to(-.18,.02);c.close_path();c.fill();c.move_to(-.82,-.03);c.line_to(-1.12,.10);c.line_to(-1.2,.10);c.line_to(-1.02,-.04);c.close_path();c.fill();c.set_source_rgb(.15,.25,.4)
    for i in range(11):c.arc(.62-i*.11,-.045,.022,0,7);c.fill()
    c.restore()
s_=lambda k:S[k][0]
C1=wt('edge','h1')-.06;C2=s_('a1')-.14;C3=wt('now','a1')-.06;C4=s_('s1')-.14;C5=wt('wind','s1')-.35;C6=wt('feels','s1')-.25;C7=s_('s2')-.14;C8=wt('faster','s2')-.12;C9=s_('s3')-.14;C10=wt('fast','s3')-.25;C11=s_('s4')-.14;C12=wt('minus','s4')-.10;C13=s_('t1')-.14;C14=wt('lower','t1')-.20;C15=wt('air','t1')-.18;C16=s_('q1')-.14;C17=wt('yes','q1')-.14;C18=VO-.02;CS=wt('jump','a1')-.04;CB=wt('never','q1')-.14
CUT=[C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18];CUT=list(map(float,CUT));C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18=CUT;CS=float(CS);CB=float(CB);HIT=(C1,C4,C8,C9,C11,C13,C16)
def title(c,t):
    for tx,y,s,col,t0 in(('WHAT HAPPENS IF',215,140,'FFFFFF',-1),('YOU FALL',415,205,'FFD21F',-1),('FROM SPACE?',630,205,'FFFFFF',C1)):
        if t>=t0:ct_(c,tx,y,s,col,k=back((t-t0)/.16) if t0>0 else 1,w=960,st=.11)
def tag(c,t,t0,x,y,tx,col='FFD21F',s=84,w=None):ct_(c,tx,y,s,col,x=x,k=back((t-t0)/.18),w=w) if t>t0 else 0
def frame(t):
    ov=[];sh=0;ex=1.;w1=lambda f,a:math.sin(t*f)*a
    if t<C1:       # HOOK: her face in the helmet, then she drops away from us
        q=cl((t-.42)/(C1-.42));a=fall(39,lp(.50,1.0,ei(q)),.10+.12*q,.62,1400,t*2,0,.3);a=man(a,'face',540+50*q,lp(1230,1290,q),lp(1.28,.62,q**1.3),lp(-.06,.30,q),1.15);sh=6*math.exp(-t*4)+2;ov.append(lambda c:title(c,t))
    elif t<C2:     # tiny over the whole Earth
        u=t-C1;q=cl(u/(C2-C1));a=fall(39-2*q,1.02+.08*q,.22+.1*u,.62,1400,200+u*3,90,.3);x,y=lp(600,520,q),lp(1000,1180,q);s=lp(.78,.24,q**.7);a=man(a,'wide',x,y,s,.4+u*1.3,1.3);sh=9*math.exp(-u*5)
        def o(c):
            g=C.LinearGradient(760,700,x,y);g.add_color_stop_rgba(0,1,.85,.2,0);g.add_color_stop_rgba(1,1,.85,.2,.8);c.set_source(g);c.set_line_width(14);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(760,700);c.line_to(x+25,y-45);c.stroke()if q>.2 else c.new_path();title(c,t)
        ov.append(o)
    elif t<C3:     # the whole idea: planes here, you up here
        u=t-C2;km=(1390-_yy[:,0])/21.5;k=np.exp(-np.maximum(km,0)/9.5);col=np.stack([.030+1.15*k,.012+.62*k,.006+.26*k],1).astype(np.float32);a=np.repeat(col[:,None],W,1);Y=lambda z:1390-21.5*z;tp=wt('planes','a1')-.1;ty=wt('way','a1')-.45;a=man(a,'wide',640,Y(39)+40+w1(3,6),.62*back((t-ty)/.25) if t>ty else .001,.05*math.sin(t*3),1.25) if t>ty else a;sh=9*math.exp(-u*5)
        def o(c):
            r=np.random.default_rng(4)
            for i in range(110):y=r.random()**1.4*820;c.arc(r.random()*1080,y,1+2.2*r.random(),0,7);c.set_source_rgba(1,1,1,(1-y/820)*.9);c.fill()
            for lay,(h0,cc) in enumerate((('8FA9C4',1),('4E7A58',2))):
                pass
            g=C.LinearGradient(0,Y(9),0,Y(0));g.add_color_stop_rgb(0,.95,.97,1);g.add_color_stop_rgb(.28,.80,.86,.93);g.add_color_stop_rgb(.42,.38,.45,.55);g.add_color_stop_rgb(1,.24,.36,.34);c.set_source(g);P=((560,0),(650,3.0),(700,4.2),(760,6.1),(800,6.6),(858,8.8),(900,7.1),(940,6.2),(985,4.3),(1020,3.8),(1080,1.6),(1080,0));c.move_to(P[0][0],Y(0))
            for x,z in P:c.line_to(x,Y(z))
            c.close_path();c.fill();c.set_source_rgba(0,.05,.12,.25);c.move_to(858,Y(8.8));c.line_to(880,Y(5));c.line_to(850,Y(3));c.line_to(905,Y(0));c.line_to(1080,Y(0));c.line_to(1080,Y(1.6));c.line_to(985,Y(4.3));c.line_to(900,Y(7.1));c.close_path();c.fill()
            c.set_source_rgb(.20,.42,.20);c.rectangle(0,Y(0),W,H);c.fill();c.set_source_rgb(.13,.30,.15);c.rectangle(0,Y(0)+70,W,H);c.fill()
            tag(c,t,C2+.25,880,Y(0)+58,'EVEREST 9 KM','FFFFFF',50)
            if t>tp:x=lp(140,330,eo((t-tp)/.5))+u*14;plane(c,x,Y(11),120*back((t-tp)/.2));tag(c,t,tp,300,Y(11)-75,'PLANES 11 KM','7FE0FF',84)
            if t>ty:
                q=eo((t-ty)/.5);c.set_line_width(13);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgba(*hx('FFD21F'));y1=Y(18.6);y2=lp(y1,Y(33),q);c.move_to(300,y1);c.line_to(300,y2);c.stroke();c.move_to(262,y2+14);c.line_to(338,y2+14);c.line_to(300,y2-44);c.close_path();c.fill();tag(c,t,ty,540,350,'YOU 39 KM','FFD21F',190)
        ov.append(o)
    elif t<C4:     # she jumps
        u=t-C3;q=cl((t-CS)/(C4-CS));a=fall(39,.42+.5*ei(q),-.06,.62,1400,0,0,.3);a=man(a,'calm',540,1000-20*u,1.02) if t<CS else man(a,'wide',560,lp(900,1330,q**1.5),lp(1.7,.55,q**.8),.1+q*.9,1.2);sh=12*math.exp(-abs(t-CS)*5) if t>CS else 2;ov.append(lambda c:ct_(c,'JUMP!',380,290,'FF5A2B',k=back((t-CS)/.16)) if t>CS else None)
    elif t<C7:     # stage 1: silence
        u=t-C4
        if t<C5:a=fall(39,.62,.10+.05*u,.60,1400,40,0,.3);a=man(a,'wide',600,960+10*u,1.35+.08*u,-.15+.1*u,1.2);sh=9*math.exp(-u*4);km=39
        elif t<C6:v=t-C5;a=fall(38,.28,.05*v,.62,1400,80,0,.3,turn=.3+.05*v,sd=.9,su=.42);a=man(a,'calm',590,1010,1.02+.05*v,.03*math.sin(t*1.5),1.15);km=38
        else:v=t-C6;a=fall(36,1.15,.3+v*.10,.62,1400,500+v*2,0,.3);a=man(a,'wide',600+w1(1.2,16),1010+w1(1.7,18),1.0,.5-v*.16,1.25);km=36
        def o(c):
            if t<C5:hud(c,t,C4,'39 KM UP','THE EDGE OF SPACE','7FE0FF')
            elif t<C6:tag(c,t,wt('wind','s1')-.35,540,290,'NO WIND','FFFFFF',170);tag(c,t,wt('sound','s1')-.35,540,480,'NO SOUND','7FE0FF',170)
            else:hud(c,t,C6,'FLOATING?','ALMOST NO AIR TO FEEL','7FE0FF')
            alti(c,km)
        ov.append(o)
    elif t<C9:     # stage 2: faster than sound
        u=t-C7;km=lp(34,28,u/(C9-C7));vv=lp(600,1357,cl(u/(C9-C7-.4)))
        if t<C8:a=fall(km,1.25,-.2-u*.12,lp(.60,.72,u),1400,700+u*5,30,.35);a=man(a,'wide',600,1000,.80+.10*u,-.5-u*.3,1.2);sh=4+5*u
        else:v=t-C8;a=fall(km,.95,.15,.66,1400,900+v*25,60,.35);a=man(a,'face',580+w1(30,5),1090,1.02+.06*v,.10+.02*math.sin(t*25),1.15);sh=20*math.exp(-v*3.5)+5
        def o(c):
            debris(c,t,5,70,'FFFFFF',2.6,a=.55)
            if t>=C8:
                v=t-C8
                for i in range(3):
                    q=cl((v-i*.09)/.75)
                    if 0<q<1:c.set_line_width(60*(1-q)+4);c.set_source_rgba(.92,.97,1,.75*(1-q));c.arc(580,1000,80+1100*eo(q),0,7);c.stroke()
            hud(c,t,C7 if t<C8 else C8,'UNDER 1 MINUTE' if t<C8 else 'BOOM!','');speed(c,vv,'FFD21F' if t<C8 else 'FF5A2B');tag(c,t,C8,540,530,'FASTER THAN SOUND','FFFFFF',74);alti(c,km)
        ov.append(o)
    elif t<C11:    # stage 3: the spin
        u=t-C9;km=lp(27,21,u/(C11-C9));an=u*2.2+1.5*u*u
        if t<C10:a=fall(km,1.30,an,.62,1400,1300,0,.4);a=man(a,'wide',590,1000,1.12,-an*.9,1.2);sh=7*math.exp(-u*4)+2
        else:
            v=t-C10;a=fall(km,.75,an*1.25,.62,1400,1400,0,.4);a=(a+fall(km,.75,an*1.25+.10,.62,1400,1400,0,.4)+fall(km,.75,an*1.25+.20,.62,1400,1400,0,.4))/3;a=man(a,'face',570+w1(13,16),1080+12*math.cos(t*13),1.14,.12*math.sin(t*9),1.1);bo=wt('black','s3')-.15;a=dark(a,cl((t-bo)/.75)*(.82+.08*math.sin(t*12))) if t>bo else a;sh=5
        def o(c):
            if t<C10:
                for i in range(3):
                    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(14);c.set_source_rgba(1,.82,.12,.85);a0=-an*1.3+i*2.094;c.arc(590,1000,400,a0,a0+1.1);c.stroke()
            hud(c,t,C9,'YOU SPIN' if t<C10 else 'TOO FAST!','IT COULD HAPPEN' if t<C10 else 'YOU COULD BLACK OUT','FF8A3C');alti(c,km)
        ov.append(o)
    elif t<C13:    # stage 4: the cold
        u=t-C11;km=lp(17,13,u/(C13-C11))
        if t<C12:a=fall(km,.55,.06*u,.62,2600,300,300+u*3,.6,turn=.2,sd=.6,su=.40);a=man(a,'wide',600,990,1.10+.10*u,.2-.2*u,1.05,(.8,.95,1.15));sh=9*math.exp(-u*4)
        else:v=t-C12;q=cl(v/1.5);a=fall(km,.45,.05,.62,2600,300,320+v*3,.6,turn=.3,sd=-1.2,su=.4)*.8;a=man(a,'cold',580+w1(37,3),1080,1.22+.04*v,.02*math.sin(t*30),1.1);a=frost(a,q)
        def o(c):
            debris(c,t,8,60,'E8F6FF',2.,a=.7)
            if t<C12:hud(c,t,C11,'15 KM UP','THE COLDEST AIR','7FE0FF')
            else:ct_(c,f'{lp(-20,-70,eo((t-C12)/.9)):.0f}°C',370,270,'7FE0FF',k=back((t-C12)/.2),st=.1)
            alti(c,km)
        ov.append(o)
    elif t<C16:    # twist: the air slows you down
        u=t-C13;km=lp(11,7,u/(C14-C13)) if t<C14 else lp(7,2.5,(t-C14)/(C15-C14)) if t<C15 else 2.4;vv=lp(900,190,cl((t-C14)/(C15-C14-.15)))
        if t<C14:a=fall(km,.85,.05*u,.62,3500,40+u*5,20,.52);a=man(a,'wide',590,960,1.05,.1+.1*u,1.15);sh=12*math.exp(-u*4)
        elif t<C15:v=t-C14;a=fall(max(km,3.4),1.0,-.05*v,.62,3500,48,24+v*3,.5);a=fog(a,cl(v*2)*cl((C15-t)*1.2+.25),t);a=man(a,'face',580+w1(21,5),1100,1.06,.05*math.sin(t*4),1.15);a=fog(a,.35*cl(v*2),t*1.1+.3,1.6);sh=lp(8,2,cl(v/1.4))
        else:v=t-C15;a=fall(2.2,.42,.02*math.sin(t*1.5),.60,6000,9.6,8+v*.25,.5,sd=.7,su=.5,turn=-.1);op=back(v/.35);y=1240+14*math.sin(t*1.8);a=man(a,'hang',560,y,.66,.03*math.sin(t*1.6),1.15);sh=14*math.exp(-v*5)
        def o(c):
            if t<C14:ct_(c,'THE TWIST',330,220,'FF5A2B',k=back(u/.2))
            elif t<C15:debris(c,t,5,50,'FFFFFF',lp(2.6,.9,cl((t-C14)/1.8)),a=.5);hud(c,t,C14,'SLOWER!','');speed(c,vv,'7CFF8A');q=eo((t-C14)/.5);c.set_line_width(34);c.set_source_rgba(0,0,0,.6);c.move_to(250,495);c.line_to(830,495);c.stroke();c.set_line_width(20);c.set_source_rgba(*hx('7CFF8A'));c.move_to(250,495);c.line_to(250+580*vv/1357,495);c.stroke()
            else:chute(c,560,y-395,760,op,.03*math.sin(t*1.6));ct_(c,'THE AIR CATCHES YOU',260,120,'FFD21F',k=back((t-C15)/.2),w=960)
            alti(c,km)
        ov.append(o)
    elif t<C18:    # the choice
        u=t-C16
        if t<C17:a=fall(39,.35,.04*u,.62,1400,80,0,.3,turn=.3,sd=.9,su=.42);a=man(a,'calm',540,985,1.12+.06*u,.02*math.sin(t*2),1.15);sh=9*math.exp(-u*4);ov.append(lambda c:ct_(c,'WOULD YOU JUMP?',350,190,'FFD21F',k=back(u/.2),w=960))
        else:
            b=t>=CB;v=t-C17;a=fall(39,1.1,.2,.62,1400,500,0,.3);a=man(a,'wide',250,960+30*v,.80,.3-v*.2,1.25);d=fall(39,.35,0,.62,1400,80,0,.3,turn=.3,sd=.9,su=.42);d=man(d,'face',800,1060,.98,.04*math.sin(t*14),1.15);a[:,540:]=d[:,540:];a[:,540:]*=1. if b else .25;a[:,:540]*=.5 if b else 1.;a[:,534:546]=1.2
            ov.append(lambda c:(tag(c,t,C17,270,430,'YES','7CFF8A',220,440),tag(c,t,CB,810,430,'NEVER','FF5A2B',200,460)))
    else:          # end card
        u=t-C18;a=fall(2.2,.30,0,.60,6000,9.6,8+u*.2,.5,sd=.5,su=.35,turn=-.1)*.72;y=1130+10*math.sin(t*1.8);a=man(a,'hang',540,y,.50,.02*math.sin(t*1.6),1.05)
        ov.append(lambda c:(chute(c,540,y-300,580,1,.02*math.sin(t*1.6)),ct_(c,'YES OR NEVER?',340,150,'FFD21F',k=back(u/.2),w=940),ct_(c,'Our movie 3:03 AM:',1530,62,'FFFFFF',f='P',a=cl(u/.2),st=.16),ct_(c,'new part every morning',1612,62,'FFFFFF',f='P',a=cl(u/.2),st=.16)))
    f=np.ascontiguousarray(post(np.ascontiguousarray(a,np.float32),ex*1.0,int(t*FPS),.014,.30,.34));c=C.Context(surf(f))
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
