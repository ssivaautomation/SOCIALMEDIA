from core import *
import cairocffi as C,math,sys,subprocess,os
from tl import S,WHO,CH,END,VO,wt
W,H,FPS=1080,1920,30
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
def pop(c,b=True):c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if b else C.FONT_WEIGHT_NORMAL)
def ct_(c,t,y,s,col='FFFFFF',a=1,x=540,k=1,f='Anton',st=.13):
    c.save();c.translate(x,y);c.scale(k,k);c.select_font_face('Anton') if f=='Anton' else pop(c);c.set_font_size(s);w=c.text_extents(t)[4];c.move_to(-w/2,0);c.text_path(t);c.set_line_join(C.LINE_JOIN_ROUND)
    if st:c.set_source_rgba(0,0,0,.92*a);c.set_line_width(s*st);c.stroke_preserve()
    c.set_source_rgba(*hx(col,a));c.fill();c.restore();return w
def heart(c,x,y,s,col,a=1):
    c.save();c.translate(x,y);c.scale(s,s);c.move_to(0,.35);c.curve_to(-1.1,-.35,-.55,-1.05,0,-.45);c.curve_to(.55,-1.05,1.1,-.35,0,.35);c.close_path();c.set_source_rgba(*hx(col,a));c.fill();c.restore()
exec(open('figs.py').read().split("def fig(")[0].split("def spl(")[1].join(["def spl(",""]) if False else "def spl("+open('figs.py').read().split("def spl(")[1].split("def hill(")[0])
def photo(c,w,h):
    """the two of them, happy, sunset beach; drawn in a w x h box at origin"""
    c.save();c.rectangle(0,0,w,h);c.clip();g=C.LinearGradient(0,0,0,h*.68)
    for o,k in((0,'3A2A5C'),(.35,'A8475F'),(.7,'F08A4B'),(1,'FFD48A')):g.add_color_stop_rgb(o,*hx(k)[:3])
    c.set_source(g);c.paint();g=C.RadialGradient(w*.5,h*.60,0,w*.5,h*.60,h*.5);g.add_color_stop_rgba(0,1,.95,.75,1);g.add_color_stop_rgba(.12,1,.9,.6,.95);g.add_color_stop_rgba(.15,1,.75,.4,.5);g.add_color_stop_rgba(1,1,.5,.2,0);c.set_source(g);c.paint()
    g=C.LinearGradient(0,h*.68,0,h);g.add_color_stop_rgb(0,.78,.42,.30);g.add_color_stop_rgb(.4,.33,.16,.20);g.add_color_stop_rgb(1,.12,.07,.12);c.set_source(g);c.rectangle(0,h*.68,w,h);c.fill()
    q=np.random.default_rng(3)
    for i in range(26):
        y=h*(.69+.17*q.random()**1.4);l=w*(.03+.12*q.random());x=w*.5+q.normal()*w*.10;c.set_source_rgba(1,.85,.55,.55*(1-(y/h-.69)/.2));c.rectangle(x-l/2,y,l,h*.004);c.fill()
    fig(c,adult,w*.43,h*.93,h*.50,'160C16','FFC98A',2.2);fig(c,girl,w*.585,h*.93,h*.455,'160C16','FFC98A',2.2)
    c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_width(h*.019);c.set_source_rgba(*hx('160C16'));c.move_to(w*.43+h*.075,h*.68);c.curve_to(w*.505,h*.74,w*.51,h*.745,w*.585-h*.055,h*.70);c.stroke();c.restore();c.new_path()
_im={}
def im(n):
    if n not in _im:_im[n]=(cv2.imread(f'img/{n}.png').astype(np.float32)/255)
    return _im[n]
def photo(c,w,h):
    a=im('happy');H0,W0=a.shape[:2]
    if w/h>.9:a=a[int(H0*.20):int(H0*.20)+int(W0*.62),int(W0*.19):int(W0*.81)]
    a=cv2.resize(a,(int(w*2),int(h*2)),interpolation=cv2.INTER_AREA);q=np.zeros((*a.shape[:2],4),np.uint8);q[...,:3]=np.clip(a*255,0,255);z=C.ImageSurface.create_for_data(memoryview(q).cast('B'),C.FORMAT_RGB24,q.shape[1],q.shape[0]);c.save();c.scale(.5,.5);c.set_source_surface(z,0,0);c.rectangle(0,0,w*2,h*2);c.fill();c.restore();c.new_path()
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def film(a,seed,vig=.45,grain=.022):
    g=np.random.default_rng(seed).normal(size=(H//2,W//2)).astype(np.float32);a=a+(cv2.resize(g,(W,H))*grain)[...,None]*(.35+a);b=cv2.GaussianBlur(cv2.resize(np.maximum(a-.6,0),(W//8,H//8)),(0,0),9);a=a+cv2.resize(b,(W,H))*.5
    a=a*(1-vig*((xx/W-.5)**2*1.6+(yy/H-.5)**2*1.3))[...,None];f=np.zeros((H,W,4),np.uint8);f[...,:3]=np.clip(a*255,0,255);return f
def hole(img,t,L=1.,z=1.,dx=0,dy=0,R0=520,cy=880):
    "a real render seen through the peephole glass"
    k=img.shape[0]/(2*R0*z);u=(xx-540)/R0;v=(yy-cy)/R0;r=np.sqrt(u*u+v*v);o=np.empty((H,W,3),np.float32)
    for q,e in enumerate((1.006,1.,.994)):o[...,q]=cv2.remap(img[...,q],(xx-540-dx)*k*e+img.shape[1]/2,(yy-cy-dy)*k*e+img.shape[0]/2,cv2.INTER_CUBIC)
    m=np.clip((1-r)*30,0,1)*(1-.72*np.clip((r-.45)/.55,0,1)**2.2);ring=np.exp(-((r-1.035)/.030)**2)*(.25+.35*np.clip(-v+u*.4,0,1));o=np.maximum(o,0)**1.28*1.12
    return film(o*(m*L)[...,None]+ring[...,None]*np.float32([.16,.30,.42])*(.35+.65*L),int(t*FPS),.1)
def face(t,z,L=1.,dx=0,dy=0):
    a=im('cover')**1.25;k=a.shape[1]/W/z;o=cv2.remap(a,(xx-540-dx)*k+a.shape[1]/2,(yy-760-dy)*k+a.shape[0]*.40,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);return film(o*L*1.05,int(t*FPS))
def phone(c,cx,cy,s,rot,timer,mode='call',t=0,lvl=0,hand=True):
    c.save();c.translate(cx,cy);c.rotate(rot);c.scale(s,s)
    g=C.RadialGradient(0,0,150,0,0,760);g.add_color_stop_rgba(0,.35,.55,1,.34);g.add_color_stop_rgba(1,.2,.4,1,0);c.set_source(g);c.arc(0,0,760,0,7);c.fill()
    if hand:
        for i,(y,l) in enumerate(((-60,84),(48,92),(152,86),(248,66))):
            rr(c,170,y,l,92,44);g=C.LinearGradient(170,0,170+l,0);g.add_color_stop_rgb(0,.23,.17,.17);g.add_color_stop_rgb(1,.055,.045,.055);c.set_source(g);c.fill()
        c.move_to(60,1900);c.line_to(-150,640);c.curve_to(-215,470,-285,330,-282,190);c.curve_to(-280,120,-240,90,-205,110);c.line_to(-120,470);c.line_to(200,380);c.curve_to(262,430,270,560,300,700);c.line_to(560,1900);c.close_path();g=C.LinearGradient(-300,0,250,300);g.add_color_stop_rgb(0,.05,.045,.06);g.add_color_stop_rgb(.35,.17,.13,.14);g.add_color_stop_rgb(1,.03,.03,.04);c.set_source(g);c.fill()
    rr(c,-212,-430,424,860,62);c.set_source_rgb(.018,.02,.026);c.fill();c.set_line_width(4);rr(c,-210,-428,420,856,60);c.set_source_rgba(.45,.52,.65,.55);c.stroke()
    c.save();rr(c,-196,-414,392,828,48);c.clip();g=C.LinearGradient(0,-414,0,414)
    for o,k in((0,'16305E'),(.5,'0E1C3A'),(1,'070C1A')):g.add_color_stop_rgb(o,*hx(k)[:3])
    c.set_source(g);c.paint()
    def tx(q,y,z,col='FFFFFF',a=1,b=True,x=0):pop(c,b);c.set_font_size(z);w=c.text_extents(q)[4];c.move_to(x-w/2,y);c.set_source_rgba(*hx(col,a));c.show_text(q);return w
    tx('3:03',-376,24,a=.9,x=-140);c.save();c.new_path();c.arc(0,-205,88,0,7);c.clip();c.translate(-118,-320);photo(c,236,236);c.restore();c.new_path();c.arc(0,-205,88,0,7);c.set_line_width(4);c.set_source_rgba(1,1,1,.5);c.stroke()
    if mode=='ring':
        for k in range(3):
            q=((t*1.1+k/3)%1);c.new_path();c.arc(0,-205,92+q*80,0,7);c.set_line_width(5);c.set_source_rgba(.5,.75,1,.6*(1-q));c.stroke()
    w=tx('Anna',-48,58,x=-22);heart(c,w/2+10,-66,24,'FF4D6D');tx('Calling...' if mode=='ring' else timer,4,32,'A9C4F5' if mode=='ring' else '7CF0A8')
    if mode!='ring':
        for i in range(23):
            q=abs(math.sin(i*1.7+t*13)*math.sin(i*.6+t*7));h=6+lvl*70*q;rr(c,-158+i*14,96-h/2,7,h,3.5);c.set_source_rgba(.55,.78,1,.9);c.fill()
        c.new_path();c.arc(0,292,58,0,7);c.set_source_rgb(.92,.20,.20);c.fill();c.save();c.translate(0,292);c.rotate(2.35);c.set_line_width(15);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(1,1,1);c.new_path();c.arc(0,20,30,3.6,5.8);c.stroke();c.restore()
    else:
        for x,col in((-105,'EB3434'),(105,'2FC25B')):c.new_path();c.arc(x,292,56,0,7);c.set_source_rgba(*hx(col));c.fill()
    c.restore()
    if hand:rr(c,-262,40,104,250,50);g=C.LinearGradient(-262,0,-150,0);g.add_color_stop_rgb(0,.07,.055,.065);g.add_color_stop_rgb(1,.33,.25,.24);c.set_source(g);c.fill()
    c.restore()
SEG={'0':'abcdef','3':'abgcd'}
def clockshot(t,k):
    """bedside clock, rainy window behind"""
    a=np.zeros((H,W,4),np.uint8);c=C.Context(surf(a));g=C.LinearGradient(0,0,0,H)
    for o,q in((0,'0B1424'),(.55,'121E33'),(.62,'070A10'),(1,'040507')):g.add_color_stop_rgb(o,*hx(q)[:3])
    c.set_source(g);c.paint();q=np.random.default_rng(5)
    for i in range(34):
        x,y,r=q.uniform(80,1000),q.uniform(260,980),q.uniform(16,52);col=q.choice(['FFB45A','FF7A4A','7FB2FF','FFE0A0']);c.arc(x,y+6*math.sin(t+i),r,0,7);c.set_source_rgba(*hx(col,q.uniform(.05,.20)));c.fill()
    a_=cv2.GaussianBlur(a[...,:3],(0,0),9);a[...,:3]=a_;c=C.Context(surf(a))
    for i in range(130):
        x=q.uniform(60,1020);y=(q.uniform(0,900)+t*q.uniform(10,190)*(i%3==0))%860+180;r=q.uniform(2,7);c.arc(x,y,r,0,7);c.set_source_rgba(.75,.85,1,q.uniform(.10,.34));c.fill()
        if i%3==0:c.set_line_width(2);c.move_to(x,y);c.line_to(x+2,y-q.uniform(30,120));c.set_source_rgba(.7,.8,1,.12);c.stroke()
    for x in(30,528,1026):c.rectangle(x,120,24,960);c.set_source_rgb(.025,.03,.045);c.fill()
    for y in(110,600,1060):c.rectangle(0,y,W,24);c.set_source_rgb(.025,.03,.045);c.fill()
    c.save();c.translate(540,1180);c.scale(k,k);c.translate(-540,-1180)
    g=C.LinearGradient(0,1420,0,1920);g.add_color_stop_rgb(0,.10,.055,.04);g.add_color_stop_rgb(1,.02,.012,.01);c.set_source(g);c.rectangle(-300,1420,1700,900);c.fill()
    g=C.RadialGradient(540,1440,20,540,1440,620);g.add_color_stop_rgba(0,1,.10,.05,.34);g.add_color_stop_rgba(1,1,.05,.02,0);c.save();c.translate(0,1080);c.scale(1,.25);c.translate(0,-80);c.set_source(g);c.rectangle(-300,1350,1700,1500);c.fill();c.restore()
    rr(c,150,1030,780,400,46);g=C.LinearGradient(0,1030,0,1430);g.add_color_stop_rgb(0,.085,.085,.10);g.add_color_stop_rgb(1,.02,.02,.026);c.set_source(g);c.fill();rr(c,196,1076,688,300,22);c.set_source_rgb(.030,.006,.008);c.fill()
    def dig(n,x):
        P=dict(a=(0,0,1,0),b=(1,0,1,1),c=(1,1,1,2),d=(0,2,1,2),e=(0,1,0,2),f=(0,0,0,1),g=(0,1,1,1));w,h=104,96
        for s,(x0,y0,x1,y1) in P.items():
            on=s in SEG[n];dx,dy=(12*(x1>x0),12*(y1>y0));c.move_to(x+x0*w+dx,1130+y0*h+dy);c.line_to(x+x1*w-dx,1130+y1*h-dy);c.set_line_cap(C.LINE_CAP_ROUND)
            if on:
                for wd,al in((60,.07),(40,.14)):c.set_line_width(wd);c.set_source_rgba(1,.08,.04,al);c.stroke_preserve()
            c.set_line_width(19);c.set_source_rgba(1,.20,.12,1 if on else .05);c.stroke()
    dig('3',262);dig('0',500);dig('3',668)
    if t%1<.6:
        for y in(1180,1270):c.arc(434,y,14,0,7);c.set_source_rgb(1,.2,.12);c.fill()
    pop(c);c.set_font_size(40);c.move_to(806,1160);c.set_source_rgb(1,.2,.12);c.show_text('AM');c.restore();del c
    f=(a[...,:3].astype(np.float32)/255)**2.2*1.5;f=np.roll(f,-230,0);f[-230:]=f[-231:-230];return f
def framed(t,k):
    a=np.zeros((H,W,4),np.uint8);c=C.Context(surf(a));g=C.LinearGradient(0,0,W,H);g.add_color_stop_rgb(0,.055,.06,.085);g.add_color_stop_rgb(1,.018,.018,.026);c.set_source(g);c.paint()
    c.translate(540,880);c.rotate(-.035+.004*t%.01);c.scale(k,k);c.translate(-390,-500);rr(c,14,30,780,1000,10);c.set_source_rgba(0,0,0,.6);c.fill();c.rectangle(0,0,780,1000)
    g=C.LinearGradient(0,0,780,1000);g.add_color_stop_rgb(0,.30,.17,.085);g.add_color_stop_rgb(1,.11,.055,.03);c.set_source(g);c.fill();c.rectangle(46,46,688,908);c.set_source_rgb(.80,.76,.68);c.fill();c.save();c.translate(96,96);photo(c,588,808);c.restore()
    g=C.LinearGradient(0,0,780,700);g.add_color_stop_rgba(0,.8,.9,1,.0);g.add_color_stop_rgba(.42,.8,.9,1,.10);g.add_color_stop_rgba(.43,.8,.9,1,0);c.set_source(g);c.rectangle(46,46,688,908);c.fill();del c
    f=(a[...,:3].astype(np.float32)/255)**2.2;y,x=np.mgrid[0:H,0:W].astype(np.float32);l=np.exp(-(((x-600)/520)**2+((y-820)/700)**2))[...,None];return f*(.10+1.15*l*np.float32([1.15,1.0,.92]))
def note(c,cx,cy,sc,rot,k):
    c.save();c.translate(cx,cy);c.rotate(rot);c.scale(sc,sc);c.translate(0,-344+(1-k)*-60);g=cl(k);rr(c,-186,-22,372,104,26);c.set_source_rgba(.96,.97,1,.97*g);c.fill();rr(c,-170,-4,66,66,16);c.set_source_rgba(.86,.12,.08,g);c.fill();c.arc(-137,29,19,0,7);c.set_source_rgba(1,1,1,g);c.fill();c.new_path();c.arc(-137,29,9,0,7);c.set_source_rgba(.1,.02,.02,g);c.fill()
    for q,y,z,b in(('Door camera',22,28,True),('Someone is at your door',55,21,False)):pop(c,b);c.set_font_size(z);c.move_to(-90,y);c.set_source_rgba(.05,.06,.1,g);c.show_text(q)
    c.restore()
TB=np.float32([1.35,.92,.62]);TR=np.float32([.55,.62,1.30])  # BGR tints
def half(t,z=1.,L=1.,gap=0):
    "one face: the phone side blue, the door side red"
    a=im('duo');k=a.shape[1]/W/z;s=np.where(xx<540,-1,1);o=cv2.remap(a,np.float32((xx-540-s*gap)*k+a.shape[1]/2),(yy-800)*k+a.shape[0]*.44,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);o*=np.where((xx<540)[...,None],TB,TR);o+=np.exp(-np.abs(xx-540)/(5+gap*.4))[...,None]*(.5+.25*math.sin(t*40));return film(o*L*1.15,int(t*FPS),.3)
def both(t,z,L=1.):
    "two Annas, one above the other, saying the same words"
    a=im('duo');k=a.shape[1]/W/z;d=(xx-540)*k;top=yy<900;y0=np.where(top,470,1290);sx=np.where(top,a.shape[1]/2+d,a.shape[1]/2-d);o=cv2.remap(a,np.float32(sx),np.float32((yy-y0)*k+a.shape[0]*.44),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);o*=np.where(top[...,None],TB,TR);o+=np.exp(-np.abs(yy-900)/5)[...,None]*.7;return film(o*L*1.2,int(t*FPS),.25)
s_=lambda k:S[k][0];e_=lambda k:S[k][1]
KH=[e_('h1')+x for x in(.22,.44,.66)]
C0=KH[0]-.06;C1=s_('a1')-.10;C2=wt('and','a1')-.10;C3=s_('a2')-.22;C4=s_('a3n')-.22;C5=wt('what','a3')-.12;C6=s_('a4')-.25;C7=s_('a5')-.35;C8=s_('a6')-.25;C9=s_('a7')-.35;C10=s_('b5')-.12;C11=s_('b6')-.35;C12=s_('b7')-.35;C13=s_('b8')-.30;C14=s_('c1')-.60;C15=e_('c2')+.30;C16=s_('s1')-.10;C17=e_('s1')+.45;C18=wt('open','d1')-.12;C19=wt('look','d1')-.12;C20=VO+.05
B1=(C15+.32,C15+.98);B2=(C15+1.10,C15+1.62)
KN0=[wt('knocking','a1')+x for x in(-.02,.22,.46)];KN=[e_('a4')+x for x in(.22,.52)];KE=[C20+x for x in(2.6,2.85,3.1)]
CUT=[C0,C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,B1[0],B2[0],C16,C17,C18,C19,C20]
NM={'N':('FFFFFF','FFD21F'),'P':('BFE0FF','6FBBFF'),'D':('FFC2B8','FF4B2B'),'M':('D6FFD9','5FE38A'),'B':('FFFFFF','FF4B2B')}
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.45):continue
        if ch[0][3] in('a1','h1','a2','s1'):return
        who=WHO[ch[0][3]];base,act=NM[who];ws=[w[2].upper().rstrip(',') for w in ch];sz=108;c.select_font_face('Anton');c.set_font_size(sz);wd=[c.text_extents(w)[4] for w in ws];sp=27;tot=sum(wd)+sp*(len(ws)-1);sc=min(1.15 if len(ws)<3 else 1,930/tot);k=.93+.07*back((t-ch[0][0]+.04)/.16)
        if who!='N':
            lab={'P':'ANNA, ON THE PHONE','D':'ANNA, AT THE DOOR','M':'DANIEL','B':'BOTH'}[who];col=act;pop(c);c.set_font_size(38);w=c.text_extents(lab)[4];rr(c,540-w/2-26,1216,w+52,62,31);c.set_source_rgba(*hx(col,.95));c.fill();c.move_to(540-w/2,1261);c.set_source_rgb(.03,.03,.05);c.show_text(lab)
        c.save();c.translate(540,1400);c.scale(k*sc,k*sc);x=-tot/2;c.set_line_join(C.LINE_JOIN_ROUND);c.select_font_face('Anton');c.set_font_size(sz)
        for w,(a,b,*_),d in zip(ws,ch,wd):
            c.move_to(x,0);c.text_path(w);al=1 if t>a-.12 else .38;c.set_source_rgba(0,0,0,.92*al);c.set_line_width(14);c.stroke_preserve();c.set_source_rgba(*hx(act if a-.03<=t<b+.02 else base,al));c.fill();x+=d+sp
        c.restore();return
def lvl(t):
    for k,(a,b) in S.items():
        if WHO[k] in 'PB' and a<=t<b:return .35+.65*abs(math.sin(t*9))
    return .05
def shake(t,ks):return sum(.030*math.exp(-(t-k)*26)*math.cos((t-k)*95) for k in ks if t>=k)
def fl(t,rate=1):  # failing corridor lamp
    n=math.sin(t*31)*math.sin(t*17.3)*math.sin(t*7.1);return 1-.75*(n>.42)*rate-.12*math.sin(t*50)*.5
def frame(t):
    ov=None;ex=1.4;sh=0;b=(.012*math.sin(t*1.9),.010*math.sin(t*2.7))
    h=lambda P:shade('hall',t,P)*1.55;tm=lambda:f'{int((t+72)//60):02}:{int((t+72)%60):02}'
    fr=None;kn=lambda K,q:sum(q*math.exp(-(t-k)*13) for k in K if t>=k)
    if t<C0:
        u=t;fr=face(t,1.02+.12*eo(u/1.6)+.03*u,(.15 if .16<u<.22 or .62<u<.66 else 1)*(1-.05*math.sin(u*37)),2*math.sin(u*31),2*math.sin(u*27))
        def ov(c):
            g=C.LinearGradient(0,1040,0,1920);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(.45,0,0,0,.70);g.add_color_stop_rgba(1,0,0,0,.95);c.set_source(g);c.paint();m=wt('my','h1')-.05;ct_(c,"SHE'S WEARING",1290,180,'FFFFFF',k=1+.10*max(0,1-u/.12));u>m and ct_(c,'MY FACE',1610,290,'FF2E16',k=1+.18*max(0,1-(u-m)/.12))
        sh=10*math.exp(-u*7)
    elif t<C1:u=t-C0;a=h([.25,1.25,5.5+.3*u,.10,-.02,.50,.0,1.8,1,shake(t,KH)*1.6,0,0,0,0])*1.9;sh=kn(KH,26)
    elif t<C2:
        u=t-C1;a=h([b[0],1.6+b[1],3.6+u*.12,.05,-.10,.62,.45,1.1,1,0,0,0,0,0])
        def ov(c):phone(c,550,1010-50*eo(u/.3),1.12,-.06,tm(),'call',t,.6);q=back(u/.2+.6);ct_(c,'HIS WIFE IS',330,170,'FFFFFF',k=q);ct_(c,'ON THE PHONE',530,170,'6FBBFF',k=q)
    elif t<C3:
        u=t-C2;a=h([-.2,1.0,4.7+u*.2,-.06,-.02,.52,.12,1.55,1,shake(t,KN0)*1.3,0,0,.03,0])*1.2;sh=kn(KN0,14)
        def ov(c):ct_(c,"AND SHE'S",330,170,'FFFFFF');(t>wt('knocking','a1')-.05) and ct_(c,'AT HIS DOOR',530,170,'FF4B2B',k=back((t-wt('knocking','a1')+.05)/.18))
    elif t<C4:
        u=t-C3;fr=half(t,1.0+.05*u,eo(u/.12)*(1-.05*math.sin(t*41)),26*ei((u-.7)/.9))
        def ov(c):
            ct_(c,'ONLY ONE',1440,190,'FFFFFF',k=back(u/.2+.5));t>wt('real','a2')-.25 and ct_(c,'IS REAL',1670,230,'FFD21F',k=back((t-wt('real','a2')+.25)/.18))
    elif t<C5:
        u=t-C4;a=h([b[0],1.6+b[1],2.6+u*.5,.02,-.11,.62,.5,1.3,1,0,0,0,.03,0])
        def ov(c):phone(c,770,1010-30*eo(u/.3),.80,.10,tm(),'call',t,.05)
    elif t<C6:u=t-C5;a=framed(t,1.12+.07*u);ex=1.45
    elif t<C7:u=t-C6;f_=max(0,math.exp(-abs(u-.55)*9)+.7*math.exp(-abs(u-.82)*14));a=h([b[0],1.6+b[1],1.0+u*.35,0,-.09,.64,.10,.9,1,shake(t,KN),.08+1.3*f_,0,0,0]);ex=1.6;sh=kn(KN,13)
    elif t<C8:
        u=t-C7;a=framed(t,1.35)*.16
        def ov(c):phone(c,545,770+7*math.sin(t*1.7),1.22+.03*u,-.04+.01*math.sin(t),tm(),'call',t,lvl(t))
    elif t<C9:u=t-C8;a=h([.05,.36,5.0+u*.22,0,.03,.45,.06,1.55,1,0,0,0,.05*math.sin(t*1.2),0])*1.15
    elif t<C10:
        u=t-C9;a=h([b[0],1.55,3.0+3.0*ei(u/(C10-C9)),0,-.06,.60,.35,1.5,1,0,0,0,0,0]);sh=5*ei(u/(C10-C9))
        def ov(c):phone(c,770,1050,.80,.10,tm(),'call',t,.05)
    elif t<C11:u=t-C10;fr=both(t,1.02+.05*u+.025*lvl(t),1.05*(1-.05*math.sin(t*39)));sh=8*math.exp(-u*9)
    elif t<C12:
        u=t-C11;fr=half(t,1.35+.09*u,.95*fl(t,.6))
    elif t<C13:
        u=t-C12;a=h([b[0],1.55+b[1],5.4,.0,-.10,.62,.42,1.1,1,0,0,0,.05,0])
        def ov(c):phone(c,545,775+5*math.sin(t*2),1.12+.04*u,-.04,tm(),'call',t,lvl(t))
    elif t<C14:
        u=t-C13;T=C14-C13;k=ei(u/T);a=h([.018*math.sin(t*5.2)*(1-k),1.6-.065*k+abs(math.sin(t*5.2))*.028*(1-k),lp(4.4,6.72,k),0,lp(-.10,-.012,k),lp(.60,.34,k),.55*(1-.96*k),1.15,1,0,0,0,.05,0])*(1-ei((u-T+.25)/.24))
    elif t<C15:u=t-C14;fr=hole(im('lips'),t,eo(u/.4)*(.93+.07*fl(t)),1.10+.10*ei(u/2.4)+.35*ei((t-s_('c2')-.6)/1.2),2*math.sin(t*1.3),20+2*math.sin(t*1.9)-150*ei((t-s_('c2')-.6)/1.2))
    elif t<C16:
        if B1[0]<=t<B1[1]:u=t-B1[0];fr=hole(im('b1')*1.25,t,1-.5*(math.sin(t*70)>.6),1.35+.05*u,0,60)
        elif B2[0]<=t<B2[1]:u=t-B2[0];fr=hole(im('b2')*1.15,t,1-.5*(math.sin(t*70)>.7),1.30+.08*u,0,60);sh=4
        else:fr=hole(im('b1'),t,.02,1.3)
    elif t<C17:
        u=t-C16;L_=.98*(1-.5*(math.sin(t*43)>.6));fr=hole(im('scare')**.85*1.25,t,L_*1.1,1.5+.55*eo(u/.18)+.14*u,-105+8*math.sin(t*61),-20+7*math.sin(t*53),660,930);sh=30*math.exp(-u*6)
        def ov(c):t>s_('s1')-.05 and ct_(c,'LET ME IN',1770,240,'FF2E16',k=1+.25*max(0,1-(t-s_('s1')+.05)/.14))
    elif t<C19:
        u=t-C17;a=h([b[0],1.55,3.0-.5*eo(u/.5),.0,-.10,.62,.42,1.1,1,0,0,0,0,0])*.8;sh=5*math.exp(-u*3)
        def ov(c):
            q=(545,775+6*math.sin(t*2),1.12+.03*u,-.04+.02*math.sin(t*9)*math.exp(-u*1.5));phone(c,*q,tm(),'call',t,lvl(t));t>C18 and note(c,*q,back((t-C18)/.25))
    elif t<C20:u=t-C19;a=h([.22,1.18,5.90+u*.07,.13,-.12,.42,.45,1.35,1,.003*math.sin(t*50)*(u>.6),0,.45*ei((u-.6)/.7),0,0])*1.15;sh=1.6*(u>.6)
    else:
        u=t-C20;fr=half(t,1.0+.03*u,.62,6);sh=kn(KE,12)
        def ov(c):
            g=C.LinearGradient(0,0,0,1920)
            for o,q in((0,.75),(.30,.45),(.42,0),(.55,0),(.68,.7),(1,.95)):g.add_color_stop_rgba(o,0,0,0,q)
            c.set_source(g);c.paint();q=back(u/.22);ct_(c,'WHAT WOULD YOU',400,140,'FFFFFF',k=q);u>.25 and ct_(c,'ASK THEM?',600,200,'FFD21F',k=back((u-.25)/.2))
            if u>1.1:
                k=back((u-1.1)/.25)*(1+.012*math.sin(t*6));c.save();c.translate(540,1320);c.scale(k,k);rr(c,-440,-118,880,236,34);c.set_source_rgba(.80,.06,.04,.96);c.fill();c.restore();ct_(c,'PART 3',1318,118,'FFFFFF',k=k,st=0);ct_(c,'COMING SOON',1414,82,'FFFFFF',k=k,st=0)
            if u>1.7:ct_(c,'Follow so you don\'t miss it',1530,46,'FFFFFF',cl((u-1.7)*4),f='P')
    f=post(a,ex,int(t*FPS),.045,.55,.55) if fr is None else fr;f=np.ascontiguousarray(f);c=C.Context(surf(f))
    if ov:ov(c)
    del c
    if sh>.5:
        q=np.random.default_rng(int(t*FPS));dx,dy=q.uniform(-sh,sh,2);z=1+sh/260;f=cv2.warpAffine(f,np.float32([[z,0,dx+540*(1-z)],[0,z,dy+960*(1-z)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    f=np.ascontiguousarray(f);c=C.Context(surf(f));caps(c,t)
    if C3<t<C20:
        al=cl((t-C3)/.4)*.92;pop(c);c.set_font_size(36);tx='3:03 AM   |   PART 2';w=c.text_extents(tx)[4];rr(c,540-w/2-28,168,w+56,60,30);c.set_source_rgba(0,0,0,.55*al);c.fill();c.move_to(540-w/2,210);c.set_source_rgba(1,1,1,al);c.show_text(tx)
    del c;f=f[...,:3]
    if t>END-.2:f=cv2.convertScaleAbs(f,alpha=cl((END-t)/.2))
    return cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
if __name__=='__main__':
    if sys.argv[1]=='still':
        fs=[cv2.resize(frame(float(x)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];n=7;fs+=[fs[0]*0]*(-len(fs)%n);cv2.imwrite('sheet.jpg',np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)])[...,::-1],[1,88])
    elif sys.argv[1]=='cuts':print(END,[round(float(x),2) for x in CUT])
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset veryfast -threads 2 -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f/FPS).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
