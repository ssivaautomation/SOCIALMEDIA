import cairocffi as C,cv2,numpy as np,math,random,sys,subprocess,os
from tl import S,CH,END,wt
cv2.setNumThreads(1)
W,H,FPS=1080,1920,30
P='dl/x/package/example/'
DAY=cv2.imread(P+'img/earth-blue-marble.jpg');NGT=cv2.imread(P+'img/earth-night.jpg')
CLD=cv2.resize(cv2.imread(P+'clouds/clouds.png',-1)[...,3],(4096,2048))
def hx(s,a=1):return tuple(int(s[i:i+2],16)/255 for i in(0,2,4))+(a,)
cl=lambda x:max(0.,min(1.,x))
eo=lambda x:1-(1-cl(x))**3
eio=lambda x:cl(x)**2*(3-2*cl(x))
back=lambda x:1+2.2*(cl(x)-1)**3+1.2*(cl(x)-1)**2
rng=np.random.default_rng(4)
def surf(a):return C.ImageSurface.create_for_data(memoryview(a).cast('B') if a.flags.c_contiguous else None,C.FORMAT_RGB24,W,H)
def new():return np.zeros((H,W,4),np.uint8)
STAR=np.zeros((H+200,W+200,3),np.uint8)
for _ in range(900):
    x,y=rng.integers(0,W+200),rng.integers(0,H+200);b=int(255*rng.random()**2.5);r=1 if rng.random()<.93 else 2
    cv2.circle(STAR,(int(x),int(y)),r,(b,int(b*.95),int(b*.88)),-1,cv2.LINE_AA)
neb=cv2.resize(cv2.GaussianBlur(rng.random((24,14)).astype(np.float32),(0,0),1.6),(W+200,H+200),interpolation=cv2.INTER_CUBIC);neb=np.clip((neb-.48)*4,0,1)
STAR=np.clip(STAR+neb[...,None]*np.array([46,20,26]),0,255).astype(np.uint8)
def globe(cx,cy,R,lon,tilt,clon,light=(-.62,.42,.66)):
    im=new();im[...,:3]=STAR[100:100+H,100:100+W]
    M=int(R*1.18);x0,x1=max(0,int(cx-M)),min(W,int(cx+M));y0,y1=max(0,int(cy-M)),min(H,int(cy+M))
    X,Y=np.meshgrid((np.arange(x0,x1)-cx)/R,-(np.arange(y0,y1)-cy)/R);X=X.astype(np.float32);Y=Y.astype(np.float32)
    r2=X*X+Y*Y;Z=np.sqrt(np.clip(1-r2,0,1));t=math.radians(tilt)
    y=Y*math.cos(t)+Z*math.sin(t);z=Z*math.cos(t)-Y*math.sin(t)
    lat=cv2.phase(np.sqrt(np.clip(1-y*y,0,1)),np.abs(y))*np.sign(y);la=(.5-lat/math.pi)*2047
    lo=np.arctan2(X,z)/(2*math.pi)+.5
    u=((lo+lon/360)%1*4095).astype(np.float32);uc=((lo+clon/360)%1*4095).astype(np.float32);la=la.astype(np.float32)
    d=cv2.remap(DAY,u,la,cv2.INTER_LINEAR).astype(np.float32);n=cv2.remap(NGT,u,la,cv2.INTER_LINEAR).astype(np.float32);c=cv2.remap(CLD,uc,la,cv2.INTER_LINEAR).astype(np.float32)/255
    dif=X*light[0]+Y*light[1]+Z*light[2];df=np.clip(dif*1.25+.08,0,1)[...,None]
    hz=np.clip(Z,0,1)
    d=d*1.55+8
    col=d*(1-c[...,None]*.92)+np.array([250,246,240],np.float32)*c[...,None]*.92
    col=col*df+n*1.25*(1-np.clip(df*4,0,1))*(1-c[...,None]*.7)
    rim=(1-hz)**2.6*np.clip(dif+.45,0,1);col+=rim[...,None]*np.array([255,150,60],np.float32)*1.05
    rr=np.sqrt(r2);al=np.clip((1-rr)*R,0,1)[...,None]
    lx=np.clip((X*light[0]+Y*light[1])/np.maximum(rr,.01)*.6+.5,0,1)
    gl=(np.exp(-np.clip(rr-1,0,1)*17)*lx*.75)[...,None]*np.array([255,140,50],np.float32)
    bg=im[y0:y1,x0:x1,:3].astype(np.float32)
    im[y0:y1,x0:x1,:3]=np.clip((bg+gl)*(1-al)+col*al,0,255).astype(np.uint8)
    return im
def font(c,s,n='Anton'):c.select_font_face(n);c.set_font_size(s)
def text(c,t,x,y,s,col='FFFFFF',a=1,al=.5,n='Anton',sh=True):
    font(c,s,n);e=c.text_extents(t);x=x-e[2]*al-e[0]
    if sh:c.move_to(x+3,y+5);c.set_source_rgba(0,0,0,.55*a);c.show_text(t)
    c.move_to(x,y);c.set_source_rgba(*hx(col,a));c.show_text(t);return e[2]
def rr(c,x,y,w,h,r):
    c.new_sub_path()
    for cx,cy,a in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):c.arc(cx,cy,r,math.radians(a),math.radians(a+90))
    c.close_path()
def box(c,x,y,w,h,col,r=0,a=1):
    rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h);c.set_source_rgba(*hx(col,a));c.fill()
def lg(c,x0,y0,x1,y1,st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for o,s,a in st:g.add_color_stop_rgba(o,*hx(s,a))
    c.set_source(g)
def rg(c,x,y,r,st):
    g=C.RadialGradient(x,y,0,x,y,r)
    for o,s,a in st:g.add_color_stop_rgba(o,*hx(s,a))
    c.set_source(g)
# ---------- city ----------
GY=1500
def mk(w,f):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,H);f(C.Context(s));return s
def sky(c):
    lg(c,0,0,0,GY,[(0,'140F33',1),(.35,'4B2359',1),(.62,'B5445C',1),(.85,'F58A4B',1),(1,'FFD08A',1)]);c.paint()
    rg(c,760,1190,620,[(0,'FFF3C9',1),(.13,'FFE3A0',.95),(.16,'FFC774',.55),(1,'FF9A4A',0)]);c.paint()
    rd=random.Random(5)
    for i in range(16):
        x,y,w=rd.uniform(-100,W),rd.uniform(560,1080),rd.uniform(200,560);box(c,x,y,w,rd.uniform(6,16),'FFC9A0',5,rd.uniform(.08,.28))
SKY=mk(W,sky)
def skyline(seed,w,lo,hi,ca,cb,win,base=GY):
    def f(c):
        rd=random.Random(seed);x=0
        while x<w:
            bw=rd.randint(70,150);h=rd.randint(lo,hi);y=base-h
            lg(c,0,y,0,base,[(0,ca,1),(1,cb,1)]);c.rectangle(x,y,bw,h);c.fill()
            if rd.random()<.35:box(c,x+bw/2-3,y-60,6,60,ca)
            if win:
                for yy in range(y+18,base-20,26):
                    for xx in range(x+12,x+bw-14,22):
                        if rd.random()<.3:box(c,xx,yy,9,13,win,0,.75)
            x+=bw+rd.choice([0,0,8,22])
    return mk(w,f)
FAR=skyline(1,2200,180,470,'A8506A','F09A62',None);MID=skyline(2,2200,240,560,'5A2B58','A84E5C','FFD98C')
rd=random.Random(11);T=42;BL=[]
for x,nw,nh,col,wn in((-60,5,17,'2B2145','FFCF70'),(170,4,12,'3A2850','FFE2A0'),(355,6,21,'221B3D','FFC860'),(625,4,14,'33244C','FFD988'),(808,6,18,'281E42','FFCB66')):
    for r in range(nh):
        for k in range(nw):
            BL.append((x+k*T,GY-(r+1)*T,col,wn if rd.random()<.55 else '4A3A66',r/nh,k,rd.random(),rd.random(),nh))
def person(c,x,y,s,rot=0,fly=0,t=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    fl=math.sin(t*17)*.22*fly
    def limb(p,w,col):
        c.set_line_width(w);c.set_source_rgba(*hx(col));c.move_to(*p[0])
        for q in p[1:]:c.line_to(*q)
        c.stroke()
    m=lambda a,b:(a[0]+(b[0]-a[0])*fly,a[1]+(b[1]-a[1])*fly)
    limb([(-8,38),m((-12,80),(-34,70+fl*40)),m((-13,122),(-66,96+fl*70))],17,'1B2440');limb([(8,38),m((12,80),(6,82-fl*40)),m((13,122),(-14,124-fl*80))],17,'263258')
    limb([(-16,-22),m((-26,8),(-52,-34-fl*50)),m((-25,40),(-84,-62-fl*80))],13,'D9631A')
    rr(c,-21,-36,42,80,17);lg(c,-21,0,21,0,[(0,'E8701E',1),(1,'FFA044',1)]);c.fill()
    limb([(16,-22),m((27,8),(46,-46+fl*50)),m((25,40),(74,-80+fl*90))],13,'FF9A3C')
    box(c,-7,-48,14,16,'C98A62',4);c.arc(0,-64,20,0,7);c.set_source_rgba(*hx('E0A177'));c.fill()
    c.arc(0,-68,21,math.pi,0);c.close_path();c.set_source_rgba(*hx('2A1A18'));c.fill()
    c.restore()
def palm(c,x,y,s,bend,t):
    c.save();c.translate(x,y);c.scale(s,s);tx,ty=bend*150,-250+abs(bend)*90
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(15);c.set_source_rgba(*hx('1C1430'));c.move_to(0,0);c.curve_to(0,-90,tx*.3,-190,tx,ty);c.stroke();c.set_line_width(11)
    for i in range(8):
        a=-math.pi+i*math.pi/7*1.0;a=a*(1-cl(bend))+(-.15+i*.05+math.sin(t*30+i)*.09)*cl(bend)
        L=125;c.move_to(tx,ty);c.curve_to(tx+math.cos(a)*L*.4,ty+math.sin(a)*L*.4-26*(1-cl(bend)),tx+math.cos(a)*L*.8,ty+math.sin(a)*L*.8-16*(1-cl(bend)),tx+math.cos(a)*L,ty+math.sin(a)*L*.9+30*(1-cl(bend)));c.stroke()
    c.restore()
def car(c,x,y,rot,col):
    c.save();c.translate(x,y);c.rotate(rot);box(c,-92,-46,184,40,col,14);c.move_to(-56,-44);c.curve_to(-40,-90,-30,-90,10,-90);c.curve_to(40,-90,50,-60,66,-44);c.close_path();c.set_source_rgba(*hx(col));c.fill()
    c.move_to(-42,-48);c.curve_to(-30,-80,-26,-80,8,-80);c.curve_to(30,-80,38,-62,48,-48);c.close_path();c.set_source_rgba(*hx('FFDCA6',.75));c.fill()
    box(c,82,-38,12,12,'FFF0B0',3)
    for k in(-54,54):
        c.arc(k,-6,20,0,7);c.set_source_rgba(*hx('0D0A18'));c.fill();c.arc(k,-6,9,0,7);c.set_source_rgba(*hx('8D86A6'));c.fill()
    c.restore()
def streaks(c,t,a,n=70,y0=200,y1=1500,sp=5200,col='FFF1DC'):
    q=random.Random(7);c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(n):
        y=q.uniform(y0,y1);L=q.uniform(160,620);v=sp*q.uniform(.7,1.3);x=(q.uniform(0,3000)+v*t)%3000-900
        c.set_line_width(q.uniform(1.5,6));g=C.LinearGradient(x,0,x+L,0);g.add_color_stop_rgba(0,*hx(col,0));g.add_color_stop_rgba(1,*hx(col,a*q.uniform(.2,.8)));c.set_source(g);c.move_to(x,y);c.line_to(x+L,y);c.stroke()
def city(c,t,ev=-1,wind=0,tear=-1,drift=0,ppl=True):
    """ev: secs since stop (loose things launch); wind 0..1; tear: secs since walls start to go"""
    c.set_source_surface(SKY);c.paint()
    for s,k in((FAR,.15),(MID,.4)):c.set_source_surface(s,-300-drift*k,0);c.paint()
    lg(c,0,1000,0,GY,[(0,'FFB070',0),(1,'FFB070',.38)]);c.rectangle(0,1000,W,500);c.fill()
    for x,y,col,wn,hf,k,r1,r2,nh in BL:
        a=0;xx,yy=x,y
        if tear>0:
            on=.15+(1-hf)*2.1+r1*.7-x/W*.2;q=tear-on
            if q>0:
                xx+=900*q*q*(1+r2)+260*q;yy+=(-240*r2-60)*q+300*q*q*r1;a=q*(5+8*r2)
                if xx>W+80:continue
            else:xx+=6*wind*hf*math.sin(t*60+y)
        if a:
            c.save();c.translate(xx+T/2,yy+T/2);c.rotate(a);box(c,-T/2,-T/2,T,T,col);box(c,-11,-13,22,26,wn);c.restore()
        else:box(c,xx,yy,T+.6,T+.6,col);box(c,xx+10,yy+8,22,26,wn,3)
    lg(c,0,GY,0,H,[(0,'3B2A46',1),(.12,'2A2038',1),(1,'120D1E',1)]);c.rectangle(0,GY,W,H-GY);c.fill();box(c,0,GY,W,8,'FFB877',0,.5)
    for i in range(9):box(c,(i*190-drift*1.0)%1710-250,1690,110,12,'F2D9A0',4,.6)
    b=eo(ev/.5)*1.0 if ev>0 else .06*math.sin(t*2);b=max(b,wind)
    palm(c,110,GY+20,1.15,b,t);palm(c,985,GY+20,.95,b,t+1)
    e=max(ev,0);u=e*e*900+e*520
    car(c,235+u*1.05,1660-e*210+e*e*150,e*2.6,'D8344A');car(c,720+u*.95,1650-e*130,e*1.9,'2A7F9E')
    if ppl:person(c,480+u,1500-e*330,1.25,min(e*2.2,1.3),eo(ev/.25) if ev>0 else 0,t)
def wave(c,t,p):
    X=-700+p*2300
    for j,(col,cb,dy,a) in enumerate((('0E3B5E','06182E',-60,1),('14597F','08233F',40,1),('1E7FA3','0B3557',150,1))):
        x=X-j*110;h=1010-j*160+30*math.sin(t*3+j);top=1560-h
        c.move_to(-50,H+10);c.line_to(-50,top+240)
        for k in range(61):
            xx=-50+(x+50)*k/60;c.line_to(xx,top+240*(1-(k/60)**1.6)+16*math.sin(k*.21+t*5+j)*(1-(k/60)**4))
        c.curve_to(x+130,top-34,x+290,top+60,x+270,top+215);c.curve_to(x+190,top+120,x+90,top+190,x+95,top+430);c.curve_to(x+105,top+720,x+230,1500,x+520,1620);c.line_to(x+640,H+10);c.close_path()
        lg(c,0,top,0,H,[(0,col,a),(1,cb,a)]);c.fill()
        q=random.Random(j+3)
        for i in range(80):
            z=q.random();px=x+270-z*330+q.gauss(0,26);py=top+190-math.sin(z*math.pi*.85)*230+q.gauss(0,20)+math.sin(t*14+i)*7
            c.new_sub_path();c.arc(px,py,q.uniform(5,30),0,7);c.set_source_rgba(.93,.98,1,q.uniform(.35,.9));c.fill()
        for i in range(60):
            px=x+q.uniform(60,680);py=1610+q.gauss(0,46)-abs(math.sin(t*9+i))*60*q.random();c.new_sub_path();c.arc(px,py,q.uniform(6,34),0,7);c.set_source_rgba(.93,.98,1,q.uniform(.3,.8));c.fill()
        c.set_line_width(5)
        for i in range(9):
            y=top+300+i*95;c.set_source_rgba(1,1,1,.10);c.move_to(-50,y);c.curve_to(x*.3,y-40+20*math.sin(t*4+i),x*.7,y+30,x+80,y-10);c.stroke()
def hud(c,n,t):
    for i in range(5):
        on=i<n;x=540+(i-2)*118;box(c,x-50,196,100,16,'FFD23F' if on else 'FFFFFF',8,1 if on else .28)
    text(c,f'SECOND {n}',540,310,86,'FFFFFF')
def cap(c,t):
    Y=560 if (wt('and','s2')-.12<=t<S['s3'][1]) else 1400
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END
        end=min(nx,ch[-1][1]+.35)
        if ch[0][0]-.03<=t<end:
            k=.86+.14*back((t-ch[0][0]+.03)/.14);ws=[w[2].upper().replace(',','') for w in ch];sz=122;font(c,sz)
            sp=30;wd=[c.text_extents(w)[4] for w in ws];tot=sum(wd)+sp*(len(ws)-1)
            sc=min(1,900/tot);c.save();c.translate(540,Y);c.scale(k*sc,k*sc);x=-tot/2
            c.set_line_join(C.LINE_JOIN_ROUND)
            for w,(a,b,*_),d in zip(ws,ch,wd):
                c.move_to(x,0);c.text_path(w);c.set_source_rgba(0,0,0,.92);c.set_line_width(20);c.stroke_preserve()
                c.set_source_rgba(*hx('FFD23F' if a<=t<b+.02 else 'FFFFFF'));c.fill();x+=d+sp
            c.restore();return
GR=[np.repeat(rng.integers(0,12,(H,W,1),dtype=np.uint8),3,2) for _ in range(3)]
yy,xx=np.mgrid[0:H,0:W];VG=np.clip(1.08-.55*(((xx-540)/760)**2+((yy-960)/1250)**2)**1.3,.35,1);VG=np.repeat((VG*255).astype(np.uint8)[...,None],3,2)
STOP=wt('seconds','s1')-1.75
G2=wt('ground','s3')+.45;YOU=wt("don","s3")-.05
SPIN=wt('starts','s7');RIP=wt('ripped','s7')
AND=wt('and','s2');MOR=wt('racing','s2')
AIR=wt('faster','s4')
def frame(t):
    sh=0;fl=0
    seg=next((k for k,v in S.items() if v[0]<=t<v[1]),'s9');a,b,_=S[seg];u=t-a
    if seg=='s1':
        q=t-STOP;L=lambda x:-120+x*95
        lon=L(t) if q<0 else L(STOP);cl_=L(t) if q<0 else L(STOP)+q*60
        im=globe(540,820,560+18*eo(q/.4),-lon,12,-cl_)
        if q>0:sh=34*math.exp(-q*3.2);fl=.7*math.exp(-q*9)
        c=C.Context(surf(im))
    elif seg=='s2' and t<AND-.12:
        im=globe(540,900,460+u*7,-u*14-30,8,-u*14-30);c=C.Context(surf(im));R=460+u*7
        k=eio((u-.5)/.7);tl=math.radians(8)
        if k>0:
            c.save();c.set_line_width(9)
            c.save();c.translate(540,900);c.scale(R*1.01,R*1.01*math.sin(tl));c.arc(0,0,1,math.pi-math.pi*k,math.pi);c.restore();c.set_source_rgba(*hx('FFD23F'));c.stroke()
            for j in range(3):
                an=((u*.55+j/3)%1)*math.pi;ax=540-math.cos(an)*R*1.01;ay=900+math.sin(an)*R*1.01*math.sin(tl);f=math.sin(an)*k
                c.new_sub_path();c.arc(ax,ay,22*f,0,7);c.set_source_rgba(*hx('FFD23F',.35));c.fill();c.new_sub_path();c.arc(ax,ay,11*f,0,7);c.set_source_rgba(1,1,1,1);c.fill()
            c.restore()
        k=cl((t-MOR)/1.6)
        if t>MOR-.1:text(c,f'{int(1670*eo(k)):,} KM/H',540,280,132,'FFD23F');text(c,'GROUND SPEED AT THE EQUATOR',540,350,44,'FFFFFF',n='Poppins')
    elif seg in('s2','s3','s4','s5'):
        im=new();c=C.Context(surf(im));c.save()
        z,fx,fy=1,540,1300
        if seg=='s2':z=1.32-.06*(t-AND);fx,fy=480,1480
        if seg=='s3':z=1.18-.0*u+.0;fx,fy=480,1500;z=1.2-.2*eo((t-YOU)/.5)
        c.translate(fx,fy);c.scale(z,z);c.translate(-fx,-fy)
        if seg=='s2':city(c,t)
        elif seg=='s3':
            city(c,t,t-YOU);q=t-G2
            if q>0:sh=26*math.exp(-q*4)
            if t>YOU:streaks(c,t,.6*eo((t-YOU)/.3),50)
        elif seg=='s4':
            city(c,t,9,1,u*.6-.2,ppl=False);streaks(c,t,.95,120);sh=5+5*cl(u/1.5)
        else:
            city(c,t,9,.8,u*.45+2.35,ppl=False);streaks(c,t,.35,50);wave(c,t,eio((u-.1)/4.3));sh=4+9*cl(u/3)
        c.restore()
        if seg=='s3' and t>G2:hud(c,1,t)
        if seg=='s4':
            hud(c,2,t);k=eo((t-AIR)/.6)
            if k>0:
                for i,(n,v,col) in enumerate((('WIND AT THE EQUATOR',1670,'FFD23F'),('SPEED OF SOUND',1235,'FFFFFF'))):
                    y=420+i*128;box(c,110,y,860,96,'0B0A18',16,.72);box(c,110,y,860*v/1670*k,96,col,16,.95)
                    text(c,n,140,y+63,40,'140F33',1,0,'Poppins',False);text(c,f'{v:,} KM/H',110+860*v/1670*k-24,y+66,50,'140F33',cl((k-.85)/.15),1,sh=False)
        if seg=='s5':hud(c,3 if u<2.3 else 4,t)
    elif seg=='s6':
        im=new();c=C.Context(surf(im));c.set_source_surface(SKY);c.paint();d=u*1500
        for s,k,y in((FAR,.35,60),(MID,.9,130)):
            for m in(0,1):c.set_source_surface(s,-(d*k)%2200-2200*m,y);c.paint()
        lg(c,0,GY+60,0,H,[(0,'3B2A46',1),(1,'120D1E',1)]);c.rectangle(0,GY+60,W,500);c.fill()
        streaks(c,t,.75,90,sp=6500)
        q=random.Random(2)
        for i in range(26):
            s=q.uniform(12,46);x=(q.uniform(0,1500)+t*q.uniform(-300,500))%1500-200;y=q.uniform(500,1500)+40*math.sin(t*3+i)
            c.save();c.translate(x,y);c.rotate(t*q.uniform(-7,7)+i);box(c,-s/2,-s/2,s,s*q.uniform(.5,1),q.choice(['2B2145','3A2850','1C1430']));c.restore()
        person(c,540+40*math.sin(t*1.9),930+46*math.sin(t*2.6),2.5,1.15+.35*math.sin(t*2.1),1,t)
        hud(c,5,t);k=cl(u/3.0);text(c,f'{2.3*k:.1f} KM',540,500,170,'FFD23F');text(c,'FROM WHERE YOU STARTED',540,566,42,n='Poppins')
        box(c,140,606,800,14,'FFFFFF',7,.3);box(c,140,606,max(14,800*k),14,'FFD23F',7);sh=5
    elif seg=='s7':
        q=t-SPIN;v=0 if q<0 else min(q*q*60,1e9)
        lon=60+(0 if q<0 else 95*(q-.6*(1-math.exp(-q/.6))));cq=60+u*18
        im=globe(540,820,560+(10*math.sin(t*40) if q>0 else 0)*math.exp(-max(q,0)*1.2),-lon,14,-cq)
        if q>0:sh=30*math.exp(-q*2.2)
        if t>RIP:sh+=24*math.exp(-(t-RIP)*3);fl=.5*math.exp(-(t-RIP)*8)
        c=C.Context(surf(im))
    elif seg=='s8':
        k=eio(u/2.4);tilt=14+58*k;R=395+15*k;lon=-70+u*12;im=globe(540,800,R,-lon,tilt,-lon-10,(-.45,.6,.66));c=C.Context(surf(im));th=math.radians(tilt)
        for la,lb,on in((0,'1,670 KM/H',.7),(60,'835 KM/H',1.5)):
            f=eo((u-on)/.5)
            if f<=0:continue
            pts=[]
            for i in range(181):
                lo=math.radians(-90+i);x=math.cos(math.radians(la))*math.sin(lo);yy_=math.sin(math.radians(la));z=math.cos(math.radians(la))*math.cos(lo)
                pts.append((540+x*R*1.01,800-(yy_*math.cos(th)-z*math.sin(th))*R*1.01 if False else 800-(yy_*math.cos(th)-z*math.sin(th))*R*1.01))
            n=int(180*f)
            for i in range(n+1):
                (c.move_to if i==0 else c.line_to)(*pts[i])
            c.set_line_width(7);c.set_source_rgba(*hx('FFD23F' if la==0 else 'FFFFFF',.95));c.stroke()
            if f>.8:
                x,y=pts[90];font(c,46);w=c.text_extents(lb)[2];box(c,540-w/2-24,y-34,w+48,68,'0B0A18',14,.85);text(c,lb,540,y+18,46,'FFD23F' if la==0 else 'FFFFFF',sh=False)
        f=back((t-wt('poles','s8')+.1)/.35)
        if t>wt('poles','s8')-.1:
            y=800-math.cos(th)*R;c.new_sub_path();c.arc(540,y,16*f,0,7);c.set_source_rgba(*hx('54E6B5'));c.fill();c.set_line_width(5)
            c.new_sub_path();c.arc(540,y,16+44*((t*1.2)%1),0,7);c.set_source_rgba(*hx('54E6B5',1-(t*1.2)%1));c.stroke()
            text(c,'POLE: ALMOST 0 KM/H',540,300,84*f+.1,'54E6B5')
    else:
        k=eio(u/6.5);im=globe(540,820,590-230*k,-(-133+u*9),-18+6*k,-(-133+u*11),(-.75,.3,.58));c=C.Context(surf(im))
    cap(c,t)
    f=im[...,:3]
    if sh>.5:
        q=np.random.default_rng(int(t*FPS));dx,dy=q.uniform(-sh,sh,2);z=1+sh/300
        f=cv2.warpAffine(f,np.float32([[z,0,dx+540*(1-z)],[0,z,dy+960*(1-z)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    f=cv2.multiply(np.ascontiguousarray(f),VG,scale=1/255);f=cv2.add(f,GR[int(t*FPS)%3])
    m=min([abs(t-v[0]) for k,v in S.items() if k!='s1']+[abs(t-AND+.12)])
    if t-max([v[0] for v in S.values() if v[0]<=t]+([AND-.12] if t>=AND-.12 else []))<.13:fl=max(fl,.35*(1-m/.13))
    if fl>.02:f=cv2.addWeighted(f,1-fl,np.full_like(f,255),fl,0)
    if t>END-.35:f=cv2.convertScaleAbs(f,alpha=cl((END-t)/.35))
    return cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
if sys.argv[1]=='still':
    fs=[cv2.resize(frame(float(x)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];n=6;fs+=[fs[0]*0]*(-len(fs)%n)
    cv2.imwrite('sheet.jpg',np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)])[...,::-1])
else:
    a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 19 -preset veryfast -threads 1 -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE)
    for f in range(a,b):p.stdin.write(frame(f/FPS).tobytes())
    p.stdin.close()
    if p.wait()==0:os.rename('tmp_'+o,o)
