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
KEY={'NOSE,','TAIL.','INSIDE!','FLASH.','DAY.','HEAT.','SUN!','BANG.','FLICKER.','AROUND','THROUGH','TWIST.','STARTED','TRIGGER','YEAR.','SEAT,','AISLE?','FUEL.','THICK.','COMPUTERS.','BACKUPS.','METAL.','NET','TWIST.','TEN','YOURS'}
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.45):continue
        if ch[0][3]=='h1':return
        ws=[w[2].upper().rstrip(',') for w in ch];sz=132;c.select_font_face('Anton');c.set_font_size(sz);wd=[c.text_extents(w)[4] for w in ws];sp=32;tot=sum(wd)+sp*(len(ws)-1);sc=min(1.15 if len(ws)<3 else 1,900/tot);k=.86+.14*back((t-ch[0][0]+.04)/.15)
        c.save();c.translate(540,1500);c.scale(k*sc,k*sc);x=-tot/2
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

_g=np.random.default_rng(3);_nz=sum(cv2.resize(_g.random((s*2,s)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)*w for s,w in((3,.42),(8,.28),(20,.17),(60,.09),(160,.06)));_nz=(_nz-_nz.min())/(_nz.max()-_nz.min());_ic=sum(cv2.resize(_g.random((s*2,s)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)*w for s,w in((90,.5),(270,.5)))
_yy,_xx=np.mgrid[0:H,0:W].astype(np.float32);_rr=np.hypot((_xx-540)/540,(_yy-960)/960)
def fog(a,k,t,sp=1.2):
    """cloud that rushes at the camera; k 0..1"""
    if k<=0:return a
    for o in(0,.5):
        q=(t*sp+o)%1;z=1+2.2*q**1.5;M=np.float32([[z,0,540*(1-z)],[0,z,960*(1-z)]]);n=cv2.warpAffine(_nz,M,(W,H),borderMode=cv2.BORDER_REFLECT);m=np.clip((n-.62+.42*k)*3.4,0,1)*math.sin(q*math.pi)*min(1,k*1.3);m=m[...,None]*.95;a=a*(1-m)+m*np.float32([1.02,.96,.92])*(.72+.5*n[...,None])
    return a
_P={n:np.load(f'img/{n}.npy').astype(np.float32) for n in('storm','deep','low','day')}
def plate(n,z=1.,x=.5,y=.5,I=0,k=1.,rot=0):
    """storm cloud plate: z zoom, (x,y) the point in the middle, I lightning inside the cloud"""
    o=_P[n];h,w=o.shape[:2];q=W/w*z*1.12;c_,s_=math.cos(rot)*q,math.sin(rot)*q;M=np.float32([[c_,-s_,540-(c_*w*x-s_*h*y)],[s_,c_,960-(s_*w*x+c_*h*y)]]);o=cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);m=o[...,0:1]
    if n=='day':return (1-o[...,2:])*np.linspace(1,0,H)[:,None,None]**1.0*np.float32([.55,.20,.05])+(1-o[...,2:])*np.float32([.55,.38,.20])+np.maximum(m,0)**1.3*np.float32([.80,.74,.70])
    return (np.clip(m-.22,0,9)**1.7*np.float32([.36,.20,.115])+np.float32([.040,.022,.012]))*k+I*np.maximum(o[...,1:2],0)*np.float32([1.05,.80,.66])
def frac(p,q,r,rg,d=7):
    P=[np.array(p,float),np.array(q,float)]
    for i in range(d):
        Q=[P[0]]
        for u,v in zip(P,P[1:]):e=v-u;L=np.hypot(*e);Q+=[(u+v)/2+np.array([-e[1],e[0]])/(L+1e-6)*rg.normal()*r*L,v]
        P=Q
    return P
_b={}
def bolt(a,p,q,seed=1,k=1.,w=9,br=7,prog=1.,r=.13,blue=1.):
    """a lightning bolt from p to q; prog lets it grow"""
    if k<.02 or prog<=.01:return a
    key=(tuple(map(int,p)),tuple(map(int,q)),seed,w,br,int(prog*24))
    if key not in _b:
        rg=np.random.default_rng(seed);sf=C.ImageSurface(C.FORMAT_A8,W,H);c=C.Context(sf);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
        def dr(P,w0,w1,al):
            n=max(2,int(len(P)*prog));
            for i in range(0,n-1,4):c.set_line_width(lp(w0,w1,i/len(P)));c.set_source_rgba(1,1,1,al);c.move_to(*P[i]);[c.line_to(*z) for z in P[i+1:min(i+5,n)]];c.stroke()
        M_=frac(p,q,r,rg);dr(M_,w,w*.7,1);d=np.array(q,float)-np.array(p,float);L=np.hypot(*d)
        for i in range(br):
            j=int(len(M_)*(.08+.8*rg.random()));an=math.atan2(d[1],d[0])+rg.choice((-1,1))*rg.uniform(.35,.95);l=L*rg.uniform(.15,.42);e=M_[j]+np.array([math.cos(an),math.sin(an)])*l
            if j<len(M_)*prog:dr(frac(M_[j],e,r,rg,6),w*.5,1.,.75)
        sf.flush();m=np.frombuffer(sf.get_data(),np.uint8).reshape(H,sf.get_stride())[:,:W].astype(np.float32)/255;s=cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA);g=cv2.resize(cv2.GaussianBlur(s,(0,0),4)*1.6+cv2.GaussianBlur(s,(0,0),16)*2.2+cv2.GaussianBlur(s,(0,0),45)*2.2,(W,H))
        if len(_b)>60:_b.clear()
        _b[key]=(m,g)
    m,g=_b[key];return a+k*(m[...,None]*np.float32([7,6.4,6])+g[...,None]*np.float32([1.9,1.05,.62])*blue)
def env(u,sus=.16):
    """flash strength after a strike: strike, two flickers, glow"""
    if u<0:return 0
    return max(math.exp(-u*9),.85*math.exp(-(u-.13)*10) if u>.13 else 0,.6*math.exp(-(u-.30)*7) if u>.30 else 0,sus)
def pl(a,n,x,y,s,rot=0,L=1.,tint=(1,1,1),blur=0,an=.5):
    """like man() but (x,y) is the middle of the picture"""
    if n not in _m:man(np.zeros((H,W,3),np.float32),n,0,0,.01)
    hh,ww=_m[n][0].shape[:2];k=W*s/ww;o=(an-.42)*hh*k;return man(a,n,x+o*math.sin(rot),y-o*math.cos(rot),s,rot,L,tint,blur)
_I={}
def im(n):
    if n not in _I:
        q=cv2.imread(f'img/{n}.png')[...,:3].astype(np.float32)/255;q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC);q=np.clip(q,0,1)
        r=q[...,2]/(q[...,1]+.02);m=cv2.GaussianBlur((np.clip((r-2.3)*1.6,0,1)*(q[...,2]>.16)).astype(np.float32),(0,0),2)[...,None];q=q*(1-m*.86)   # light inside the mouth
        _I[n]=q**np.float32([2.15,1.95,1.75])
    return _I[n]
def mask(n):
    """the window glass, found in the flash picture"""
    k='m'+n
    if k not in _I:
        q=cv2.resize(cv2.imread(f'img/{n}.png')[...,:3],(W,H)).min(2);m=(q>WT[n]).astype(np.uint8);m[:,:0]=0;c,l,st,_=cv2.connectedComponentsWithStats(m);ok=[i for i in range(1,c) if st[i,0]<420 and st[i,4]>9000 and st[i,1]>350 and st[i,1]+st[i,3]<1500];o=np.isin(l,ok).astype(np.float32);_I[k]=cv2.GaussianBlur(cv2.morphologyEx(o,cv2.MORPH_CLOSE,np.ones((9,9))),(0,0),1.5)[...,None]
    return _I[k]
WT=dict(face=236,cabf=236)
def zoom(a,z,x=540,y=800,dx=0,dy=0):return cv2.warpAffine(a,np.float32([[z,0,x*(1-z)+dx],[0,z,y*(1-z)+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def cabin(t,I,base='cab',fl='cabf',sd=3,gl=1.,win=(240,820)):
    """his seat: the flash comes through the window; storm and bolt outside"""
    a=im(base)*(1-min(1,I)*.9)*gl+im(fl)*I*1.0;m=mask('cabf' if fl=='cabf' else 'face');o=plate('storm',1.3,.45+t*.01,.5,.22*I,.9);x,y=win;o=bolt(o,(x+50,y-330),(x-20,y+330),sd,min(1.3,I*1.6),9,5);return a*(1-m)+o*m
def rain(c,t,n=70,a=.35,an=.25):
    g=np.random.default_rng(8);c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(n):
        q=(g.random()+t*(2.2+g.random()))%1;x=g.random()*1400-160;l=50+90*g.random();y=q*2300-200;c.set_line_width(1.5+2*g.random());c.set_source_rgba(.75,.86,1,a*g.random());c.move_to(x-q*an*900,y);c.line_to(x-q*an*900-l*an,y+l);c.stroke()
def topim():
    if 'top' not in _I:
        q=cv2.imread('img/top.png',-1);q=cv2.resize(cv2.rotate(q,cv2.ROTATE_90_COUNTERCLOCKWISE),(236,236),interpolation=cv2.INTER_AREA).astype(np.float32);q[...,:3]*=q[...,3:]/255;q=np.ascontiguousarray(q.clip(0,255).astype(np.uint8));_I['top']=(C.ImageSurface.create_for_data(memoryview(q).cast('B'),C.FORMAT_ARGB32,236,236),q)
def cockpit(c,t,gl):
    """dark flight deck in front of the storm; the screens glitch"""
    c.set_source_rgb(.060,.072,.098);c.move_to(0,1010);c.curve_to(300,930,780,930,1080,1010);c.line_to(1080,1920);c.line_to(0,1920);c.close_path();c.fill();c.set_source_rgb(.045,.052,.070);c.rectangle(0,0,1080,215);c.fill()
    for x0,x1 in((-10,60),(500,520),(1020,1100)):
        c.move_to(x0 if x0 else 0,200);c.line_to(x0+62,200);c.line_to(x1+45,1000);c.line_to(x1-25,1000);c.close_path();c.fill()
    g=np.random.default_rng(2)
    for j in range(4):
        for i in range(13):on=g.random()<.45;c.rectangle(52+i*76,1620+j*66,52,34);c.set_source_rgb(*((.95,.70,.25) if on and g.random()<.5 else (.35,.75,.95) if on else (.12,.14,.18)));c.fill()
    for i in range(3):
        x,y,w,h=40+i*345,1030,310,300;c.save();c.rectangle(x-8,y-8,w+16,h+16);c.set_source_rgb(.10,.11,.14);c.fill();c.rectangle(x,y,w,h);c.clip();dx=14*math.sin(t*90+i) if gl else 0;c.translate(x+w/2+dx,y+h/2)
        if gl and i==1:c.set_source_rgb(.02,.03,.05);c.paint()
        elif i==0:
            c.save();c.rotate(.10*math.sin(t*3));c.set_source_rgb(.10,.45,.90);c.rectangle(-300,-300,600,300);c.fill();c.set_source_rgb(.42,.26,.10);c.rectangle(-300,0,600,300);c.fill();c.set_source_rgb(1,1,1);c.set_line_width(5);c.move_to(-300,0);c.line_to(300,0);c.stroke()
            for k in(-80,-40,40,80):c.move_to(-32,k);c.line_to(32,k);c.stroke()
            c.restore();c.set_source_rgb(1,.85,.1);c.set_line_width(10);c.move_to(-95,0);c.line_to(-35,0);c.move_to(35,0);c.line_to(95,0);c.stroke()
        elif i==1:
            c.set_source_rgb(.02,.04,.07);c.paint();c.set_line_width(4)
            for r in(45,90,135):c.arc(0,90,r,math.pi,2*math.pi);c.set_source_rgba(.3,.9,1,.8);c.stroke()
            for r,an,cc in((70,-1.9,(1,.3,.2)),(100,-1.3,(1,.8,.1)),(85,-1.0,(.2,.9,.3))):c.arc(r*math.cos(an),90+r*math.sin(an),22,0,7);c.set_source_rgba(*cc,.85);c.fill()
            c.set_source_rgb(1,1,1);c.move_to(0,70);c.line_to(-14,102);c.line_to(14,102);c.close_path();c.fill()
        else:
            c.set_source_rgb(.02,.04,.07);c.paint()
            for k in range(4):v=.55+.25*math.sin(t*2+k)+(.3*math.sin(t*60+k) if gl else 0);c.rectangle(-120+k*65,110,40,-200*cl(v));c.set_source_rgb(*((.3,1,.5) if k<3 else (1,.75,.1)));c.fill()
        c.restore()
def mini(c,t,where,lab):
    """small plane seen from above: shows where the lightning is"""
    x,y=150,1120;c.arc(x,y,132,0,7);c.set_source_rgba(.01,.03,.08,.72);c.fill_preserve();c.set_line_width(5);c.set_source_rgba(1,1,1,.85);c.stroke()
    topim()
    c.set_source_surface(_I['top'][0],x-118,y-118);c.paint();pu=1+.18*math.sin(t*14)
    if where=='ring':
        for i in range(7):
            u=(t*1.1+i/7)%1;dot(c,x+(13 if i%2 else -13),y-108+u*214,6,t,'7FE0FF')
    else:dx,dy=dict(nose=(0,-109),wing=(-103,28),tail=(0,100))[where];dot(c,x+dx,y+dy,13*pu,t)
    ct_(c,lab,y+190,54,'FFD21F',x=x,st=.2,w=270)
s_=lambda k:S[k][0]
g_=lambda k:s_(k)-.14;f_=lambda w,k,d=.12:wt(w,k)-d
C1=wt('lightning','h1')+.28;C2=g_('a1');C3=f_('you','a1');C4=g_('s1');C5=f_('night','s1');C8=g_('s3');C9=f_('lights','s3',.25);C6=g_('s2');C7=f_('five','s2');F1=g_('fu');F2=f_('so','fu');K1=g_('co');K2=f_('so','co');C10=g_('s4');M1=g_('mo');M2=f_('so','mo');C11=g_('t1');C12=f_('your','t1');N9=g_('p1');C13=f_('triggered','p1',.3);C14=g_('f1');Y2=f_('maybe','f1');C15=g_('q1');C16=f_('window','q1');C17=VO-.02;CF=f_('flash','s1',.05);CB=f_('bang','s3',.05);CA=f_('aisle','q1');CN=f_('not','s4',.1);CU=f_('runs','a1',.1);CT=f_('tail','a1');CH_=f_('heat','s2',.05);CX=f_('fuel','fu',.0);CP_=f_('computers','co',.05)
for _n in 'C1 C2 C3 C4 C5 C6 C7 C8 C9 C10 C11 C12 C13 C14 C15 C16 C17 F1 F2 K1 K2 M1 M2 N9 Y2 CF CB CA CN CU CT CH_ CX CP_'.split():globals()[_n]=float(globals()[_n])
CUT=sorted([C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,F1,F2,K1,K2,M1,M2,N9,Y2]);HIT=(C1,CF,C5,CH_,CB,C12,M2)
def NOSE(x,y,s):return (x+(NX-.5)*W*s,y+(NY-.5)*W*s)
NX,NY=.279,.470;TIP=(900,760)
def seatim(c,x,y,w):
    if 'seat' not in _I:q=cv2.imread('img/seat.png',-1).astype(np.float32);q[...,:3]=np.clip(q[...,:3]*1.15,0,255)*q[...,3:]/255;q=np.ascontiguousarray(q.clip(0,255).astype(np.uint8));_I['seat']=(C.ImageSurface.create_for_data(memoryview(q).cast('B'),C.FORMAT_ARGB32,q.shape[1],q.shape[0]),q)
    q=_I['seat'];k=w/q[1].shape[1];c.save();c.translate(x-w/2,y-k*q[1].shape[0]/2);c.scale(k,k);c.set_source_surface(q[0],0,0);c.paint();c.restore()
def title(c,t):
    for tx,y,s,col in(('WHAT HAPPENS IF',225,140,'FFFFFF'),('LIGHTNING HITS',425,205,'FFD21F'),('YOUR PLANE?',640,215,'FFFFFF')):ct_(c,tx,y,s,col,w=980,st=.11,k=1+.05*math.exp(-t*9))
def tag(c,t,t0,x,y,tx,col='FFD21F',s=84,w=None):ct_(c,tx,y,s,col,x=x,k=back((t-t0)/.18),w=w) if t>t0 else 0
def num(c,t,t0,n,tx,col='FFD21F'):
    k=back((t-t0)/.2);ct_(c,n,400,330,'FFFFFF',x=150,k=k,st=.09)
    return k
def split(t):
    L_=zoom(cabin(t,.35+.65*env((t*1.1)%1.1,.0),win=(240,820)),1.0,540,800,-10,0);R_=im('aisle');o=np.empty((H,W,3),np.float32);o[:,:540]=L_[:,140:680];o[:,540:]=R_[:,200:740];return o
def frame(t):
    ov=[];sh=0;ex=1.;w1=lambda f,a:math.sin(t*f)*a
    if t<C1:       # HOOK: the bolt hits the nose
        u=t;I=env(u+.02,.25);a=plate('storm',1.25+.08*u,.52,.50,.10+1.1*I,1.1);px,py=590,1130;s=1.62+.10*u;n=(px-.365*W*s*1.0,py)
        a=pl(a,'p34',px,py,s,-.03+.01*w1(9,1),1.15*(1-.6*I));a=pl(a,'p34f',px,py,s,-.03+.01*w1(9,1),1.05*I) if 0 else a+(pl(np.zeros_like(a),'p34f',px,py,s,-.03+.01*w1(9,1),1.3*I))
        q=NOSE(px,py,s);a=bolt(a,(930,-40),q,4 if u<.14 else 9 if u<.34 else 13,I*1.2,13,9);a=bolt(a,q,(60,1920),21,I*.5,6,5);sh=16*math.exp(-u*5)+3;ov+=[lambda c:rain(c,t),lambda c:title(c,t)]
    elif t<C2:     # his face
        u=t-C1;I=env(u,.18);a=zoom(cabin(t,I,'facen' if 0 else 'face','face',5,1.,(170,1040))*lp(.45,1.,min(1,I)),1.03+.05*u,620,900);sh=10*math.exp(-u*5)+2;ov.append(lambda c:title(c,t))
    elif t<C4:     # the whole idea in one picture
        u=t-C2;z=ei((t-C3)/.45);a=plate('deep',1.15+.02*u,.5,.5,.12,.55);s=.96;x0,x1=540-W*s*.457,540+W*s*.457;y=900;ny=y+18;ty_=y-40;k1=1 if t>C2+.25 else 0;I=env(t-C2-.25,.45)
        a=pl(a,'side',540,y,s,0,1.25);p=cl((t-CU)/(CT-CU))
        if t>C2+.25:a=bolt(a,(200,420),(x0+4,ny),3+int(t*9)%3,min(1,I*1.1),10,6)
        if t>CT:a=bolt(a,(x1-6,ty_),(900,1420),6+int(t*9)%3,min(1,env(t-CT,.5)*1.1),10,6)
        if t>CU:
            for e,dy in((.9,-38),(1,40)):
                xe=lp(x0+10,x1-40,p*e+.0);a=bolt(a,(x0+6,ny),(lp(x0,x1,.14),y+dy),30+int(t*16)%4,.8,6,0,r=.05);a=bolt(a,(lp(x0,x1,.14),y+dy),(max(xe,x0+150),y+(dy if dy<0 else 26)),31+int(t*16)%5,.9,7,3,r=.035) if p>.14 else a
        sh=7*math.exp(-max(0,t-C2-.25)*6)
        def o(c):
            if t<C3:ct_(c,'THE WHOLE IDEA',250,110,'FFFFFF',st=.14);tag(c,t,C2+.25,150,1120,'IN','FFD21F',130);tag(c,t,CU,540,720,'METAL SKIN','7FE0FF',104) if t>CU else None;tag(c,t,CT,770,1160,'OUT','FFD21F',130)
            if z>0:
                R_=250*back((t-C3)/.3);c.save();c.arc(540,960,R_,0,7);c.clip();seatim(c,540,1010,R_*3.3);c.restore();c.arc(540,960,R_,0,7);c.set_line_width(14);c.set_source_rgba(*hx('FFD21F'));c.stroke();ct_(c,'YOU ARE INSIDE',340,190,'FFD21F',k=back((t-C3)/.2),w=960)
        ov.append(o)
    elif t<C8:     # 5: the flash
        if t<C5:
            I=env(t-CF,.15)*1.15 if t>CF else 0;a=zoom(cabin(t,I,sd=7),1.02+.05*(t-C4),500,820);ex=1.15;sh=10*math.exp(-(t-CF)*6) if t>CF else 1
        else:
            u=t-C5;I=env(u,.30);a=plate('low',1.15+.05*u,.5,.52,.15+1.9*I,1.);a=pl(a,'rear',560+u*12,980,1.25,.02*math.sin(t*5),1.0+1.1*I);a=bolt(a,(860,-30),(330,520),17 if u<.3 else 23,I,11,9);a=bolt(a,(330,520),(120,1500),18,I*.7,7,7);sh=12*math.exp(-u*5)+2;ov.append(lambda c:rain(c,t))
        ov.append(lambda c:(num(c,t,C4,'5','') ,ct_(c,'THE FLASH' if t<C5 else 'NIGHT = DAY',360,170,'FFD21F',x=650,k=back((t-(CF if t<C5 else C5))/.2),w=760) if t>CF else 0,mini(c,t,'nose','NOSE')))
    elif t<C6:     # 4: the bang
        if t<C9:
            u=t-CB;I=env(u,.25) if u>0 else 0;a=plate('storm',1.3+.1*max(0,u),.50,.46,.12+1.3*I,1.1);a=pl(a,'p34',570,1010,1.45,.06*math.sin(t*31)*math.exp(-max(0,u)*3) if u>0 else 0,1.1+.9*I);q=NOSE(570,1010,1.45);a=bolt(a,(160,-40),q,61,I*1.2,13,9);sh=30*math.exp(-u*4)+3 if u>0 else 1
            def o(c):
                rain(c,t)
                for i in range(4):
                    z=cl((u-i*.10)/.8)
                    if 0<z<1:c.set_line_width(70*(1-z)+4);c.set_source_rgba(.92,.97,1,.75*(1-z));c.arc(q[0],q[1],60+1200*eo(z),0,7);c.stroke()
                num(c,t,C8,'4','');ct_(c,'THE BANG',360,200,'FF5A2B',x=650,k=back(u/.2),w=760) if u>0 else None;mini(c,t,'tail','TAIL')
            ov.append(o)
        else:
            u=t-C9;on=(u>.14 and int(u*13)%3!=0 and u<.75) or .95<u<1.02 or u>1.12;a=zoom(im('cab') if on else im('cabd')*1.9,1.05+.04*u,500,820,w1(37,4),w1(29,4));m=mask('cabf');a=a if on else a+.02;ex=1.15;sh=5;ov.append(lambda c:(num(c,t,C8,'4',''),ct_(c,'LIGHTS FLICKER',360,170,'FFD21F' if on else 'FFFFFF',x=650,k=back(u/.2),w=760),mini(c,t,'tail','TAIL')))
    elif t<F1:     # 3: the heat
        if t<C7:
            u=t-CH_;I=env(u,.35) if u>0 else .0;a=plate('deep',1.2,.45+.02*(t-C6),.5,.15+1.2*I,1.1);sz=1.+.03*(t-C6);tx_=(430+.478*W*sz,1000-.040*H*sz);a=pl(a,'tip',430,1000,sz,0,1.0+.8*I);a=bolt(a,(980,-40),tx_,41+int(t*10)%3,I*1.3,15,9) if u>0 else a;sh=13*math.exp(-u*5) if u>0 else 1;a=a+np.exp(-((_xx-tx_[0])**2+(_yy-tx_[1])**2)/(2*(150)**2))[...,None]*np.float32([.9,1.3,2.2])*I
            ov.append(lambda c:(debris(c,t,5,30,'FFC24A',1.4,a=.7*I) if 0 else None,num(c,t,C6,'3',''),ct_(c,'THE HEAT',360,190,'FF8A3C',x=650,k=back((t-CH_)/.2),w=760) if t>CH_ else 0,mini(c,t,'wing','WING TIP')))
        else:
            v=t-C7;a=plate('deep',1.1,.3,.5,.05,.45);R_=165;cx,cy=285,930;d=np.hypot(_xx-cx,_yy-cy);nn=cv2.warpAffine(_nz,cv2.getRotationMatrix2D((540,960),t*6,.5),(W,H),borderMode=cv2.BORDER_REFLECT);li=np.sqrt(np.clip(1-(d/R_)**2,0,1));m=np.clip((R_-d)/3,0,1)[...,None];su=(.45+.75*li*(.55+1.0*nn))[...,None]*np.float32([.16,.95,2.6]);a=a*(1-m)+su*m+(np.exp(-np.maximum(d-R_,0)/90)*.55)[...,None]*np.float32([.05,.42,1.2])*(1-m);g=eo((t-C7-.15)/1.0);a=bolt(a,(820,1090-560*g),(790,1090),50+int(t*11)%4,1.1,16,8)
            def o(c):
                for x,h,col,lab,tp in((285,0,'FF9A2B',"SUN'S SURFACE",'5,500°C'),(800,0,'7FE0FF','LIGHTNING','28,000°C')):ct_(c,lab,1195,66 if x<500 else 84,'FFFFFF',x=x,st=.18,w=470);ct_(c,tp,1300,96,col,x=x,st=.16,w=470)
                ct_(c,'5X HOTTER',330,250,'FF8A3C',k=back((t-C7)/.2),w=960);ct_(c,'than the surface of the Sun',430,58,'FFFFFF',f='P',st=.2)
            ov.append(o);sh=6*math.exp(-v*5)
    elif t<K1:     # 2: the fuel in the wings
        if t<F2:       # x-ray from above
            u=t-F1;a=plate('deep',1.15+.03*u,.5,.5,.12,.55);a=pl(a,'topb',540,960,1.25,.02*math.sin(t*2),.55);Z=lambda x,y:(540+(x-.5)*W*1.25,960+(y-.5)*W*1.25);fw=wt('fuel','fu')-.1;k=cl((t-fw)/.3);ti=Z(.085,.62);I=env(t-fw-.2,.5) if t>fw+.2 else 0;a=bolt(a,(40,330),ti,141+int(t*10)%3,I*1.1,12,8);sh=9*math.exp(-u*5)
            def o(c):
                for sd in(1,-1):
                    P=[Z(.5+sd*x,y) for x,y in((.065,.425),(.20,.500),(.395,.600),(.395,.622),(.20,.560),(.065,.540))];c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgba(1,.55,.08,k*(.72+.18*math.sin(t*9)));c.fill_preserve();c.set_line_width(7);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(1,.88,.35,k);c.stroke()
                num(c,t,F1,'2','');tag(c,t,fw,650,360,'THE FUEL','FFB02E',190,760);tag(c,t,wt('inside','fu')-.1,540,520,'INSIDE THE WINGS','FFFFFF',110,900);mini(c,t,'wing','WING')
        else:          # cut through the wing skin
            u=t-F2;a=plate('deep',1.5,.4,.45,.2,.6);w_=(_yy>900)&(_yy<1010);f_=_yy>=1010;a=np.where(w_[...,None],(.50+.30*_ic+.25*np.exp(-((_yy-915)/14)**2))[...,None]*np.float32([1.05,1.,.95]),a);wv=1060+10*np.sin(_xx/70+t*5)+6*np.sin(_xx/31-t*7);a=np.where((f_&(_yy<1385))[...,None],np.where((_yy>wv)[...,None],(np.clip(1.25-(_yy-1060)/420,.35,1.3)*(.85+.25*_nz))[...,None]*np.float32([.03,.42,1.25]),np.float32([.05,.04,.035])),a);a=np.where((_yy>=1385)[...,None],np.float32([.05,.045,.04]),a)
            I=env(u%.62,.45);x=540+60*math.sin(int(t/.62)*2.3);a=bolt(a,(760,520),(x,900),151+int(t*10)%4,I*1.2,16,8)
            for sd in(1,-1):a=bolt(a,(x,898),(540+sd*560,895),161+int(t*16)%5,.8,7,3,r=.035)
            sh=6*math.exp(-u*5)+2;tb=wt('burn','fu')-.2
            def o(c):num(c,t,F1,'2','');tag(c,t,F2,650,360,'EXTRA THICK','FFD21F',170,760);tag(c,t,tb,540,500,'SHOULD NOT BURN THROUGH','7CFF8A',100,960);ct_(c,'WING SKIN',985,70,'FFFFFF',x=800,st=.2);ct_(c,'FUEL',1250,130,'FFFFFF',x=800,st=.16);mini(c,t,'wing','WING')
        ov.append(o)
    elif t<C10:    # 1: the computers
        if t<K2:
            u=t-K1;kf=wt('computers','co')-.1;I=env(t-kf,.12) if t>kf else .05;a=plate('storm',1.5,.5,.52,.1+1.1*I,1.1);a=bolt(a,(720,300),(430,860),171,I,10,7);sh=12*math.exp(-(t-kf)*6)+1 if t>kf else 1;gl=t>kf and u%.36<.10
            def o(c):cockpit(c,t,gl);num(c,t,K1,'1','');tag(c,t,kf,650,360,'COMPUTERS','7FE0FF',180,760)
        else:
            u=t-K2;a=plate('deep',1.4,.6,.4,.06,.35);y=930;sh=5*math.exp(-u*5);kb=wt('backups','co')-.15;yy=(_yy-y)
            for q in(-1,1):a=a+0
            m=(abs(yy)<125);br=.5+.5*np.sin((_xx+yy*1.2)/9.)*np.sin((_xx-yy*1.2)/9.);a=np.where(m[...,None],((.25+.75*np.sqrt(np.clip(1-(yy/125)**2,0,1)))*(.35+.55*br))[...,None]*np.float32([.95,.98,1.]),a);co_=m&(_xx>420)&(_xx<1080)&(abs(yy)<82);a=np.where(co_[...,None],np.float32([.05,.045,.045]),a)
            for i,cc in enumerate(([.1,.25,1.1],[.15,.9,.2],[1.1,.45,.1])):
                v_=yy-(-50+i*50);a=np.where((m&(_xx>420)&(abs(v_)<20))[...,None],(.3+.8*np.sqrt(np.clip(1-(v_/20)**2,0,1)))[...,None]*np.float32(cc),a)
            a=bolt(a,(60,480),(150,y-125),181+int(t*10)%3,env(u,.6),13,7)
            for sg in(-1,1):a=bolt(a,(150,y-125) if sg<0 else (20,y+122),(1080,y+sg*122),191+int(t*16)%5+sg,.8,7,3,r=.03)
            def o(c):
                num(c,t,K1,'1','');ct_(c,'SHIELDED WIRES',360,160,'FFD21F',x=650,k=back(u/.2),w=760);ct_(c,'METAL SHIELD',y-170,66,'FFFFFF',x=700,st=.2)
                if t>kb:
                    for i in range(3):k=back((t-kb-i*.12)/.2) if t>kb+i*.12+.005 else .001;k=max(k,.001);x=450+i*210;c.save();c.translate(x,1205);c.scale(k,k);c.arc(0,0,58,0,7);c.set_source_rgba(.05,.45,.18,.95);c.fill_preserve();c.set_line_width(8);c.set_source_rgb(.49,1,.54);c.stroke();c.set_line_width(15);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(1,1,1);c.move_to(-24,2);c.line_to(-6,22);c.line_to(27,-20);c.stroke();c.restore()
                    tag(c,t,kb,540,510,'PLUS BACKUPS','7CFF8A',120)
                mini(c,t,'nose','NOSE')
        ov.append(o)
    elif t<M1:     # the metal tube protects you
        u=t-C10;a=plate('deep',1.2+.03*u,.5,.45,.10,.6);cx,cy,R_=560,960,345;d=np.hypot(_xx-cx,_yy-cy);ins=np.clip((R_-d)/2,0,1)[...,None];a=a*(1-ins)+ins*(np.float32([.20,.17,.15])*(1.25-.8*(d/R_)[...,None]))
        ring=np.clip((R_+26-d)/2,0,1)*np.clip((d-R_+14)/2,0,1);an_=np.arctan2(_yy-cy,_xx-cx);a=a*(1-ring[...,None])+ring[...,None]*(.45+.40*np.cos(an_*2+1.2))[...,None]*np.float32([1.1,1.0,.92])
        pt=lambda g,r=R_+10:(cx+math.cos(g)*r,cy+math.sin(g)*r);a0=-2.3;I=env(u,.55);a=bolt(a,(90,330),pt(a0),71+int(t*9)%3,I*1.1,13,6);pr=eo(u/.9)
        for sd in(1,-1):
            n_=9;st=int(t*18)
            for i in range(n_):
                if i/n_<pr:a=bolt(a,pt(a0+sd*math.pi*i/n_),pt(a0+sd*math.pi*(i+1)/n_),80+(st+i*3)%7,.55,7,1,r=.07)
        if pr>.9:a=bolt(a,pt(a0+math.pi),(1010,1420),90+int(t*9)%3,.9,12,6)
        sh=8*math.exp(-u*5)
        def o(c):
            c.save();c.arc(cx,cy,R_-16,0,7);c.clip();seatim(c,cx,cy+120,960);c.restore()
            ct_(c,'AROUND YOU',330,210,'7CFF8A',k=back(u/.2),w=960);tag(c,t,CN,540,500,'NOT THROUGH YOU','FFFFFF',118,960);mini(c,t,'ring','THE SKIN')
        ov.append(o)
    elif t<C11:    # new planes: a hidden metal net
        if t<M2:u=t-M1;a=plate('day',1.25+.03*u,.45,.52,0);a=pl(a,'dayp',560-u*16,1000,1.35,.02*math.sin(t*2),1.15);sh=5*math.exp(-u*5);ov.append(lambda c:(ct_(c,'NEW PLANES',320,210,'FFFFFF',k=back(u/.2),w=940),tag(c,t,wt('not','mo')-.15,540,500,'NOT MADE OF METAL?','FFD21F',150,960)))
        else:
            u=t-M2;g=eo(u/1.1);a=plate('deep',1.3,.5,.5,.1,.45);sk=_yy>620;dp=np.maximum(_yy-420,20)/900.;X_=(_xx-540)/dp;Y_=900/dp;gx=np.abs((X_/46)%1-.5)*46*dp;gy=np.abs((Y_/46)%1-.5)*46*dp*dp;ln=np.clip(3.2*dp+.6-np.minimum(gx,gy),0,1);weave=(.5+.5*np.sign(np.sin(X_/7)*np.sin(Y_/7)))*.03;b_=(.035+weave)[...,None]*np.float32([1.1,1,.95]);hx_,hy_=540,960;d=np.hypot((_xx-hx_)*1.,(_yy-hy_)*1.5);wave=np.exp(-d/(160+620*g))*(.7+.5*np.sin(d/42-t*20));cu=ln[...,None]*(np.float32([.10,.34,.80])*(.45+.5*cl(u/.5))+wave[...,None]*np.float32([3.2,2.2,1.5])*g);a=np.where(sk[...,None],(b_+cu)*(1-.55*np.clip((_yy-1250)/120,0,1))[...,None],a);a=bolt(a,(820,330),(hx_,hy_),201+int(t*10)%4,env(u,.6)*1.1,14,8);sh=8*math.exp(-u*5)
            ov.append(lambda c:(ct_(c,'HIDDEN METAL NET',330,200,'FFD21F',k=back(u/.2),w=960),tag(c,t,M2+.55,540,480,'INSIDE THE SKIN','FFFFFF',100)))
    elif t<C14:    # twist: the plane starts it
        if t<C12:u=t-C11;a=plate('storm',1.15,.45,.5,.10,1.);a=pl(a,'rear',lp(430,560,u/.9),1000,lp(1.0,1.1,u),0,1.2);sh=12*math.exp(-u*5);ov+=[lambda c:rain(c,t),lambda c:ct_(c,'THE TWIST',360,240,'FF5A2B',k=back(u/.2),w=960)]
        elif t<N9:
            u=t-C12;g=eo((u-.15)/.55);I=max(.35*(u>.15),env(u-.7,.5) if u>.7 else 0);a=plate('storm',1.3+.06*u,.55,.5,.1+1.1*I,1.1);px,py,s=570,1010,1.45;a=pl(a,'p34',px,py,s,.01*w1(8,1),1.15+.7*I);q=NOSE(px,py,s);q2=(px+.19*W*s,py+.07*W*s);a=bolt(a,q,(40,250),101+int(t*12)%2,.5+I,11,10,prog=g);a=bolt(a,q2,(1040,1900),111+int(t*12)%2,.5+I,11,10,prog=g);sh=3+(16*math.exp(-(u-.7)*6) if u>.7 else 0);ov+=[lambda c:rain(c,t),lambda c:(ct_(c,'YOUR PLANE',300,190,'FFFFFF',k=back(u/.2),w=900),tag(c,t,wt('started','t1')-.15,540,490,'MAY START IT!','FFD21F',180,960))]
        elif t<C13:
            u=t-N9;a=plate('low',1.2+.03*u,.5,.5,.25,.7);sh=5*math.exp(-u*5);topim()
            def o(c):
                ct_(c,'9 IN 10',340,290,'FFD21F',k=back(u/.2),w=900);ct_(c,'STRIKES',500,120,'FFFFFF')
                for i in range(10):
                    x,y=150+(i%5)*195,760+(i//5)*300;k=back((u-.08-i*.06)/.18) if u>.08+i*.06 else 0;k=max(k,.001);c.save();c.translate(x,y);c.scale(k*.72,k*.72);c.arc(0,0,128,0,7);c.set_source_rgba(*((1,.78,.08,.95) if i<9 else (.10,.14,.22,.9)));c.fill_preserve();c.set_line_width(7);c.set_source_rgba(1,1,1,.9);c.stroke();c.set_source_surface(_I['top'][0],-118,-118);c.paint();c.restore()
            ov.append(o)
        else:
            u=t-C13;g=eo((u-.35)/.6);a=plate('deep',1.15,.5,.5,.08+.5*(u>.95)*env(u-.95,.2),.8);s=.84;y=980;x0,x1=540-W*s*.457,540+W*s*.457;a=pl(a,'side',540,y,s,-.03,1.25);I=.7+.6*env(u-.95,.2);a=bolt(a,(x0+4,y+26),(260,590),121+int(t*12)%2,I,10,8,prog=g) if u>.35 else a;a=bolt(a,(x1-4,y-56),(850,1380),131+int(t*12)%2,I,10,8,prog=g) if u>.35 else a;sh=2+(12*math.exp(-(u-.95)*6) if u>.95 else 0)
            def o(c):
                for i in range(6):
                    for y_,ch,col in((590+22*math.sin(i*2.1),'+','FF8A3C'),(1350+20*math.sin(i*1.7),'–','7FE0FF')):ct_(c,ch,y_,170,col,x=130+i*164,k=(1+.10*math.sin(t*9+i))*back((u-i*.04)/.2),st=.12)
                ct_(c,'CHARGED CLOUD',330,170,'FF8A3C',w=900,k=back(u/.2));tag(c,t,C13+.9,540,470,'PLANE SETS IT OFF','FFFFFF',100,900)
            ov.append(o)
    elif Y2<=t<C15:
        u=t-Y2;a=zoom(im('aisle')*1.25,1.04+.04*u,520,800);ex=1.15;sh=6*math.exp(-u*5);ov.append(lambda c:ct_(c,'MAYBE YOURS?',360,230,'FFD21F',k=back(u/.2),w=960))
    elif t<C15:    # once a year
        u=t-C14;a=plate('day',1.1+.03*u,.5,.50,0);a=pl(a,'dayp',540+u*30,1010-u*12,1.20,-.03,1.15);sh=5*math.exp(-u*5)
        def o(c):
            ct_(c,'ABOUT ONCE',300,220,'FFFFFF',k=back(u/.2),w=940);tag(c,t,wt('year','f1')-.25,540,520,'A YEAR','FFD21F',220)
            for i in range(12):
                x,y=130+(i%12)*68,600;k=cl((u-.1-i*.05)/.1);c.rectangle(x,y,56,62);c.set_source_rgba(*((1,.82,.12,k) if i==8 else (1,1,1,.92*k)));c.fill_preserve();c.set_line_width(5);c.set_source_rgba(0,0,0,.8*k);c.stroke()
                if i==8 and k>=1:c.set_source_rgb(0,0,0);c.move_to(x+34,y+6);c.line_to(x+14,y+36);c.line_to(x+27,y+36);c.line_to(x+20,y+57);c.line_to(x+43,y+26);c.line_to(x+30,y+26);c.close_path();c.fill()
        ov.append(o)
    elif t<C16:    # the choice
        u=t-C15;I=env(u,.2);a=zoom(cabin(t,I,sd=9),1.25-.05*u,470,830);ex=1.15;sh=9*math.exp(-u*5);ov.append(lambda c:ct_(c,'IN A STORM',360,230,'FFD21F',k=back(u/.2),w=960))
    else:
        e=t>=C17;a=split(t);b=t>=CA;ex=1.15
        if e:a*=.42
        else:a[:,540:]*=1. if b else .22;a[:,:540]*=.35 if b else 1.
        a[:,534:546]=1.2
        if not e:ov.append(lambda c:(tag(c,t,C16,270,430,'WINDOW','FFD21F',190,470),tag(c,t,CA,810,430,'AISLE','7FE0FF',190,440)))
        else:u=t-C17;ov.append(lambda c:(ct_(c,'WINDOW OR AISLE?',380,150,'FFD21F',k=back(u/.2),w=980),ct_(c,'Tell me below',490,70,'FFFFFF',f='P',st=.16),ct_(c,'Our movie 3:03 AM:',1430,62,'FFFFFF',f='P',a=cl(u/.2),st=.16),ct_(c,'new part every morning',1512,62,'FFFFFF',f='P',a=cl(u/.2),st=.16)))
    f=np.ascontiguousarray(post(np.ascontiguousarray(a,np.float32),ex*1.0,int(t*FPS),.014,.30,.34));c=C.Context(surf(f))
    if sh>.4:
        del c;p_=t*21;q_=np.random.default_rng(int(t*FPS));dx,dy=sh*(math.sin(p_)+.5*q_.uniform(-1,1)),sh*(math.cos(p_*1.3)+.5*q_.uniform(-1,1));z_=1+sh/240;f=np.ascontiguousarray(cv2.warpAffine(f,np.float32([[z_,0,dx+540*(1-z_)],[0,z_,dy+960*(1-z_)]]),(W,H),borderMode=cv2.BORDER_REFLECT));c=C.Context(surf(f))
    for o in ov:o(c)
    if t<C17:caps(c,t)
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
