from core import *
import cairocffi as C,math,sys,subprocess,os
from tl import S,WHO,CH,END,VO,wt
W,H,FPS=1080,1920,30
SX,SY=60,-20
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
def face(t,z,L=1.,dx=0,dy=0,n='cover',g=1.25):
    a=im(n)**g;k=a.shape[1]/W/z;o=cv2.remap(a,(xx-540-dx)*k+a.shape[1]/2,(yy-760-dy)*k+a.shape[0]*.40,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);return film(o*L*1.05,int(t*FPS))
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
def feed(t,n='empty',z=1.1,dx=0,dy=0,L=1.,gl=0.):
    "the door camera, live, full screen"
    a=im(n);k=a.shape[0]/1920/z;q=np.random.default_rng(int(t*FPS)+9);b=np.repeat(q.normal(size=80)*(q.random(80)<.12+.5*gl),24)[:H]*(3+130*gl);u=(xx-540-dx+b[:,None].astype(np.float32))*k+a.shape[1]/2;v=(yy-960-dy)*k+a.shape[0]/2
    o=np.maximum(cv2.remap(a,u,v,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT),0)**1.1;l=o.mean(2,keepdims=True);o=(l*.62+o*.38)*np.float32([1.02,1.14,.90])*1.45*L;o*=(1-.09*((yy%8)<3))[...,None]
    if gl>.02:o+=cv2.resize(q.random((H//4,W//4)).astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST)[...,None]*.45*gl
    return film(o,int(t*FPS),.25,.03)
def ui(c,t,tag='LIVE'):
    pop(c);c.set_font_size(40)
    if tag!='LIVE' or t%1<.65:c.new_path();c.arc(82,300,15,0,7);c.set_source_rgba(1,.16,.10,1);c.fill()
    for tx,x in((tag,112),(f'03:03:{int(14+t)%60:02} AM',738)):c.move_to(x,315);c.text_path(tx);c.set_source_rgba(0,0,0,.6);c.set_line_width(7);c.stroke_preserve();c.set_source_rgba(1,1,1,.95);c.fill()
    c.set_font_size(34);c.move_to(68,372);c.text_path('FRONT DOOR');c.set_source_rgba(1,1,1,.75);c.fill()
def box(c,x,y,w,h,lab,col='5CFF8A',k=1):
    w*=k;h*=k;l=min(w,h)*.26;c.set_line_width(8);c.set_source_rgba(*hx(col));c.set_line_cap(C.LINE_CAP_ROUND)
    for sx in(-1,1):
        for sy in(-1,1):c.move_to(x+sx*(w/2-l),y+sy*h/2);c.line_to(x+sx*w/2,y+sy*h/2);c.line_to(x+sx*w/2,y+sy*(h/2-l));c.stroke()
    pop(c);c.set_font_size(44);e=c.text_extents(lab)[4];rr(c,x-e/2-20,y-h/2-78,e+40,62,12);c.set_source_rgba(*hx(col));c.fill();c.move_to(x-e/2,y-h/2-31);c.set_source_rgb(0,.05,.02);c.show_text(lab)
def card(c,k,yr):
    c.save();c.translate(540,800);c.scale(k,k);rr(c,-440,-330,880,660,56);c.set_source_rgba(.96,.97,.99,.98);c.fill()
    def tx(q,y,z,col,b=True,x=0):pop(c,b);c.set_font_size(z);w=c.text_extents(q)[4];c.move_to(x-w/2,y);c.set_source_rgba(*hx(col));c.show_text(q);return w
    c.save();c.new_path();c.arc(-262,-130,130,0,7);c.clip();c.translate(-432,-300);photo(c,340,340);c.restore();c.new_path();c.arc(-262,-130,130,0,7);c.set_line_width(8);c.set_source_rgba(*hx('2FC25B'));c.stroke()
    tx('Face recognised',-170,46,'3A4458',False,130);w=tx('ANNA',-60,118,'0C1220',True,100);heart(c,100+w/2+48,-96,38,'FF4D6D')
    c.rectangle(-390,40,780,3);c.set_source_rgba(0,0,0,.14);c.fill();tx('Last visit',112,50,'3A4458',False)
    if yr>0:c.save();c.translate(0,235);c.scale(yr,yr);c.translate(0,-235);c.select_font_face('Anton');c.set_font_size(142);w=c.text_extents('1 YEAR AGO')[4];c.move_to(-w/2,275);c.set_source_rgba(*hx('E0180C'));c.show_text('1 YEAR AGO');c.restore()
    else:tx('checking'+'.'*(1+int(-yr*4)%3),215,60,'8A93A5',False)
    c.restore()
s_=lambda k:S[k][0];e_=lambda k:S[k][1]
_w=lambda q:[w[0] for w in __import__('tl').W_ if w[3]==q]
_a=_w('a1');_b=_w('a2');_c=_w('a3');_d=_w('c3')
C0=0.;C1=s_('a1')-.12;C2=_a[6]-.08;C3=s_('b1')-.22;D1=s_('d1')-.20;C4=s_('c1')-.25;C5=s_('a2')-.30;C6=_b[6]-.02;C7=s_('c2')-.35;C8=s_('b2')-.35;C10=s_('a3')-.15;C11=e_('a3')+.12;C12=s_('s1')-.10;C13=e_('s1')+.40;C14=_d[5]-.06;D2=_d[7]-.05;C15=VO+.05;C9=C10
KN=[C2+.02,C2+.28,C2+.54,C2+1.35,C2+1.6];KD=[C5-.45,C5-.22];KE=[C15+1.35,C15+1.57,C15+1.79];NM_=C6
CUT=[C0,C1,C2,C3,D1,C4,C5,C6,C7,C8,C10,C11,C12,C13,C14,D2,C15]
NM={'N':('FFFFFF','FFD21F'),'P':('BFE0FF','6FBBFF'),'D':('FFC2B8','FF4B2B'),'M':('D6FFD9','5FE38A'),'B':('FFFFFF','FFB347')}
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.45):continue
        if ch[0][3] in('h1','s1','c3'):return
        who=WHO[ch[0][3]];base,act=NM[who];ws=[w[2].upper().rstrip(',') for w in ch];sz=108;c.select_font_face('Anton');c.set_font_size(sz);wd=[c.text_extents(w)[4] for w in ws];sp=27;tot=sum(wd)+sp*(len(ws)-1);sc=min(1.15 if len(ws)<3 else 1,930/tot);k=.93+.07*back((t-ch[0][0]+.04)/.16)
        if who!='N':
            lab={'P':'ANNA, ON THE PHONE','D':'ANNA, AT THE DOOR','M':'DANIEL','B':'BOTH VOICES'}[who];col=act;pop(c);c.set_font_size(38);w=c.text_extents(lab)[4];rr(c,540-w/2-26,1216,w+52,62,31);c.set_source_rgba(*hx(col,.95));c.fill();c.move_to(540-w/2,1261);c.set_source_rgb(.03,.03,.05);c.show_text(lab)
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
DOOR=7.0
def tags(c,k):
    for x,q,col in((270,'PHONE','6FBBFF'),(810,'DOOR','FF4B2B')):
        c.save();c.translate(x,1235);c.scale(k,k);rr(c,-190,-82,380,150,34);c.set_source_rgba(*hx(col,.96));c.fill();c.restore();ct_(c,q,1277,112,'0A0A10',x=x,k=k,st=0)
def prn(n,_c={}):
    "the photo as a paper print, 1200 x 1610"
    if n not in _c:
        a=np.clip(im(n)**.86*1.42,0,1);p=np.full((1610,1200,3),(.80,.86,.88),np.float32);p+=cv2.GaussianBlur(np.random.default_rng(1).normal(size=p.shape[:2]).astype(np.float32),(0,0),1.2)[...,None]*.03;p[60:1410,60:1140]=a
        q=np.zeros((1610,1200,4),np.uint8);q[...,:3]=np.clip(p*255,0,255);z=C.ImageSurface.create_for_data(memoryview(q).cast('B'),C.FORMAT_RGB24,1200,1610);c=C.Context(z);c.select_font_face('Gelasio',C.FONT_SLANT_ITALIC,C.FONT_WEIGHT_NORMAL);c.set_font_size(118);w=c.text_extents('one year ago')[4];c.move_to(600-w/2,1535);c.set_source_rgb(.10,.10,.22);c.show_text('one year ago');del c
        _c[n]=q[...,:3].astype(np.float32)/255
    return _c[n]
def pic(t,n,u,v,z,rot=0,L=1.,bg=1.):
    "paper print held in the dark: print point (u,v) sits at screen (540,820)"
    M=cv2.getRotationMatrix2D((u,v),math.degrees(rot),z);M[:,2]+=(540-u,820-v);p=prn(n);o=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC);m=cv2.warpAffine(np.ones(p.shape[:2],np.float32),M,(W,H));sd=cv2.GaussianBlur(np.roll(m,40,0),(0,0),30)
    b=np.float32([.13,.085,.06])*(.35+.9*np.exp(-(((xx-540)/620)**2+((yy-900)/820)**2)))[...,None]*(1-.75*sd)[...,None]*bg
    l=(.80+.35*np.exp(-(((xx-620)/560)**2+((yy-760)/700)**2)))[...,None];return film(b*(1-m[...,None])+o*m[...,None]*l*L,int(t*FPS),.35,.018)
def crop(t,n,u,v,z,L=1.,g=.9,k=1.35,rot=0):
    M=cv2.getRotationMatrix2D((u,v),math.degrees(rot),z);M[:,2]+=(540-u,760-v);return film(np.clip(np.maximum(cv2.warpAffine(im(n),M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0)**g*k,0,1.2)*L,int(t*FPS),.4,.03)
def onfloor(a,P,x0,z0,w,l,rot,n='grave0'):
    "paste the print on the hall floor of shade('hall')"
    cy,sy,cp,sp=math.cos(P[3]),math.sin(P[3]),math.cos(P[4]),math.sin(P[4]);D=[]
    for sx,sz in((-1,1),(1,1),(1,-1),(-1,-1)):
        qx,qz=sx*w/2,sz*l/2;X=x0+qx*math.cos(rot)-qz*math.sin(rot)-P[0];Z=z0+qx*math.sin(rot)+qz*math.cos(rot)-P[2];Y=.014-P[1]
        x,z=X*cy-Z*sy,Z*cy+X*sy;y,z=Y*cp-z*sp,z*cp+Y*sp;D.append((540+x/z/P[5]*540,960-y/z/P[5]*540))
    p=prn(n);M=cv2.getPerspectiveTransform(np.float32([(0,0),(1200,0),(1200,1610),(0,1610)]),np.float32(D));o=cv2.warpPerspective(p,M,(W,H),flags=cv2.INTER_AREA);m=cv2.warpPerspective(np.ones(p.shape[:2],np.float32),M,(W,H));return a,o,m,D
def split(t,u,L=(1,1)):
    A=face(t,.80+.02*u,1.05*L[0],0,-190,'soft',1.05)[...,:3];B=face(t+.5,.80+.02*u,1.15*L[1],0,-190+0,'cover')[...,:3];o=np.zeros((H,W,4),np.uint8);A=np.roll(A,-10,1);y0=250
    o[:,:540,:3]=A[:,270:810];o[:,540:,:3]=B[:,270:810];o[:,536:544,:3]=255;return o
def view(t,n,fx,fy,z,L=1.,cx=540,cy=820,g=1.1,rot=0,vig=.45):
    "any still: image point (fx,fy, 0 to 1) sits at screen (cx,cy)"
    a=im(n);k=a.shape[1]/W/z;X,Y=xx-cx,yy-cy;X,Y=X*math.cos(rot)+Y*math.sin(rot),Y*math.cos(rot)-X*math.sin(rot);o=np.maximum(cv2.remap(a,(X*k+fx*a.shape[1]).astype(np.float32),(Y*k+fy*a.shape[0]).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0)**g;return film(o*L,int(t*FPS),vig)
def dark(c,st):
    g=C.LinearGradient(0,0,0,1920)
    for o,q in st:g.add_color_stop_rgba(o,0,0,0,q)
    c.set_source(g);c.paint()
def bubble(c,k):
    c.save();c.translate(540,365);c.scale(k,k);rr(c,-370,-105,740,190,60);c.set_source_rgba(.96,.97,.99,.98);c.fill();pop(c,False);c.set_font_size(36);c.move_to(-315,-42);c.set_source_rgba(.35,.40,.5,1);c.show_text('Anna   |   9:41 PM');pop(c);c.set_font_size(64);c.move_to(-315,42);c.set_source_rgba(.05,.07,.12,1);c.show_text('Still at work');w=c.text_extents('Still at work')[4];heart(c,-315+w+62,24,34,'FF4D6D');c.restore()
def stack(t,u,hl=0):
    z=1+.012*u;A=view(t,'cover',.44,.31,.95*z,1.6*(1.15 if hl==1 else .85 if hl==2 else 1),540,390,1.2,vig=.2);B=view(t+.3,'slot1',.5,.462,.80*z,1.3*(1.15 if hl==2 else .7 if hl==1 else 1),540,1040,1.05,vig=.2);o=np.zeros((H,W,4),np.uint8);o[:690]=A[:690];o[830:]=B[830:];return o
def stackui(c,t,kq,k1,k2):
    dark(c,((0,.55),(.12,0),(.64,0),(.72,.75),(1,.96)));c.rectangle(0,690,W,140);c.set_source_rgb(.02,.02,.03);c.fill();ct_(c,'WHERE SHOULD HE RUN?',806,118,'FFD21F',k=kq)
    for y,q,col,k in((590,'BEDROOM','FFB347',k1),(1330,'FRONT DOOR','FF4B2B',k2)):
        c.save();c.translate(540,y);c.scale(k,k);rr(c,-270,-68,540,136,34);c.set_source_rgba(*hx(col,.97));c.fill();c.restore();ct_(c,q,y+38*k,104,'0A0A10',k=k,st=0)
def tint(t,z,L=1.,dx=0,dy=0):
    "the cover face: one half blue, one half red"
    a=im('cover');k=a.shape[1]/W/z;o=np.maximum(cv2.remap(a,(xx-540-dx)*k+.5*a.shape[1],(yy-760-dy)*k+.36*a.shape[0],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0)**1.12
    m=np.clip((xx-540-dx)/(90*z)+.5,0,1)[...,None];l=o.mean(2,keepdims=True);b=(o*.45+l*.55)*np.float32([1.75,1.05,.62]);r=(o*.6+l*.4)*np.float32([.42,.58,1.75]);return film((b*(1-m)+r*m)*1.75*L,int(t*FPS),.6)
def pair(t,l,r,z=.74,hot=0):
    "two Annas in the dark, one on each side"
    o=np.zeros((H,W,3),np.float32)
    for n,cx,L,sx,tn in(('left',262,l,-1,(1.35,1.02,.70)),('right',818,r,1,(.55,.75,1.35))):
        a=im(n);k=a.shape[1]/W/z;d=4*math.sin(t*1.3+sx);p=np.maximum(cv2.remap(a,(xx-cx-d)*k+.5*a.shape[1],(yy-700)*k+.36*a.shape[0],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0)**1.15
        m=np.clip((xx-540)*sx/90+.15,0,1)*np.clip((1500-yy)/420,0,1)*np.clip((yy-60)/260,0,1);o+=p*(m*L*1.45)[...,None]*np.float32(tn)
    return film(o,int(t*FPS),.15)
def who(c,t,kl,kr,kq=1):
    dark(c,((0,.75),(.16,.1),(.5,0),(.66,.45),(1,.9)));ct_(c,'WHO IS HIS',262,118,'FFFFFF',k=kq);ct_(c,'REAL WIFE?',400,142,'FFD21F',k=kq)
    for x,q,col,k in((270,'LEFT','6FBBFF',kl),(810,'RIGHT','FF4B2B',kr)):
        if k<=0:continue
        c.save();c.translate(x,1215);c.scale(k,k);rr(c,-205,-88,410,166,36);c.set_source_rgba(*hx(col,.97));c.fill();c.restore();ct_(c,q,1260,126,'0A0A10',x=x,k=k,st=0)
def lab(c,q,col,k):
    c.save();c.translate(540,330);c.scale(k,k);pop(c);c.set_font_size(54);w=c.text_extents(q)[4];rr(c,-w/2-34,-54,w+68,92,46);c.set_source_rgba(*hx(col,.95));c.fill();c.move_to(-w/2,12);c.set_source_rgb(.03,.03,.05);c.show_text(q);c.restore()
def frame(t):
    ov=None;ex=1.4;sh=0;kn=lambda K,q:sum(q*math.exp(-(t-k)*13) for k in K if t>=k);fr=None
    if t<C1:
        u=t;fr=tint(t,1.04+.17*eo(u/1.4)+.03*u,(.2 if .16<u<.22 or .62<u<.66 else 1),2*math.sin(u*31))
        def ov(c):
            dark(c,((0,0),(.54,0),(.74,.72),(1,.95)));m=wt('not','h1')-.05;ct_(c,'ONE OF US IS',1440,180,'FFFFFF',k=1+.10*max(0,1-u/.12));u>m and ct_(c,'NOT HUMAN',1680,222,'FF2E16',k=1+.18*max(0,1-(u-m)/.12))
        sh=10*math.exp(-u*7)
    elif t<C2:
        u=t-C1;fr=view(t,'bed',.5,.46,1.02+.10*u,1.25,cy=840,g=1.1)
        def ov(c):lab(c,'BEDROOM','6FBBFF',back(u/.25))
    elif t<C3:
        u=t-C2;fr=view(t,'door0',.5,.47,1.25+.10*u,1.5,cy=840,g=1.15);sh=kn(KN,16)
        def ov(c):lab(c,'FRONT DOOR','FF4B2B',back(u/.25))
    elif t<D1:u=t-C3;fr=view(t,'left',.5,.36,1.06+.06*u,1.35*eo(u/.25+.2),540+3*math.sin(t*.9),760,1.1)
    elif t<C4:u=t-D1;fr=view(t,'right',.5,.36,1.14+.09*u,1.35*(.3 if .05<u<.10 else 1),540,760,1.15,rot=.02*u);sh=7*math.exp(-u*7)
    elif t<C5:u=t-C4;fr=film((framed(t,1.16+.05*u)*1.7+np.float32([.030,.024,.030]))*eo(u/.3+.15),int(t*FPS),.3);sh=kn(KD,14)
    elif t<C6:
        u=t-C5;x=cl((u-.55)/.9);x=ei(x)*2;k=min(1,int(x));m=x-k;A=im(f'hand{k}');B=im(f'hand{k+1}');key=round(x,3)
        _im['h_']=A if m<.33 else B if m>.66 else cv2.addWeighted(A,.5,B,.5,0);fr=view(t,'h_',.5,.50,1.06+.16*u,1.35,cy=830,g=1.1);sh=3*(0<x<2)
    elif t<C7:
        u=t-C6;n=(u<.10 or .18<u<.24 or .42<u<.50);fr=view(t,'door0',.5,.47,1.10+.03*u,1.5 if n else .16,cy=840,g=1.15);sh=8*math.exp(-u*7)
    elif t<C8:u=t-C7;fr=view(t,'door1',.53,.455,1.15+.20*ei(u/1.6),1.75*eo(u/.6),cy=820,g=1.05)
    elif t<C10:u=t-C8;q=cl(u/.45);fr=pair(t,q*(.85+.15*math.sin(t*9)),q*(.85+.15*math.sin(t*9+2)))
    elif t<C11:
        o,d=_c[2]-.05,_c[5]-.05;fr=pair(t,1.1 if t<(o+d)/2+.3 else .30,.30 if t<(o+d)/2+.3 else 1.1,.76)
    elif t<C12:u=(t-C11)/(C12-C11);fr=pair(t,.30*(1-u)**2,1.0*(1-u)**1.5+.03,.78+.05*u)
    elif t<C13:
        u=t-C12;fr=view(t,'scare',.5,.37,.98+.30*eo(u/.14)+.16*u,2.1*(1-.4*(math.sin(t*43)>.8)),540+6*math.sin(t*61),800+6*math.sin(t*53),1.6);sh=34*math.exp(-u*6)
        def ov(c):t>s_('s1')-.05 and ct_(c,'CHOOSE ME!',1600,186,'FF2E16',k=1+.25*max(0,1-(t-s_('s1')+.05)/.14))
    else:
        u=t-C13;w=t-C14;x=t-D2;e=t-C15
        if e<0:fr=pair(t,1.1 if x<0 else .6,1.1 if w<0 or x>0 else .6);sh=7*math.exp(-u*7)
        else:fr=pair(t,1,1);sh=kn(KE,14)
        def ov(c):
            g=1+.04*math.sin(t*7)*(e>0);who(c,t,0 if w<0 else back(w/.2+.3)*g,0 if x<0 else back(x/.2+.3)*(2-g),back(u/.2+.5))
            if e>.15:k=back((e-.15)/.25);c.save();c.translate(540,1516);c.scale(k,k);rr(c,-440,-112,880,224,34);c.set_source_rgba(.80,.06,.04,.97);c.fill();c.restore();ct_(c,'PART 7',1514,112,'FFFFFF',k=k,st=0);ct_(c,'COMING SOON',1604,78,'FFFFFF',k=k,st=0)
    f=post(a,ex,int(t*FPS),.045,.55,.55) if fr is None else fr;f=np.ascontiguousarray(f);c=C.Context(surf(f))
    if ov:ov(c)
    del c
    if sh>.5:
        q=np.random.default_rng(int(t*FPS));dx,dy=q.uniform(-sh,sh,2);z=1+sh/260;f=cv2.warpAffine(f,np.float32([[z,0,dx+540*(1-z)],[0,z,dy+960*(1-z)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    f=np.ascontiguousarray(f);c=C.Context(surf(f));caps(c,t)
    if C3<t<C12-.1:
        al=cl((t-C3)/.4)*.92;pop(c);c.set_font_size(36);tx='3:03 AM   |   PART 6';w=c.text_extents(tx)[4];rr(c,540-w/2-28,168,w+56,60,30);c.set_source_rgba(0,0,0,.55*al);c.fill();c.move_to(540-w/2,210);c.set_source_rgba(1,1,1,al);c.show_text(tx)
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
