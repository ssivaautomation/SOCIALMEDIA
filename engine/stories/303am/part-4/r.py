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
_a=[w[0] for w in __import__('tl').W_ if w[3]=='a1'];_b=[w[0] for w in __import__('tl').W_ if w[3]=='a4'];_d=[w[0] for w in __import__('tl').W_ if w[3]=='c2']
C0=0.;C1=s_('a1')-.12;C2=_a[6]-.08;C3=_a[10]-.10;C4=s_('a2')-.30;C5=s_('b1')-.22;C6=s_('a3')-.25;C7=s_('b2')-.25;C8=s_('d1')-.40;C9=s_('a4')-.25;C10=_b[6]-.10;C11=s_('s1')-.10;C12=e_('s1')+.42;C13=_d[4]-.12;C14=VO+.05
KN=[C2-.02,C2+.20,C2+.42];NM_=s_('c1')-.05;KD=[C7-.5,C7-.28,C7-.06];KE=[C14+1.9,C14+2.12,C14+2.34]
CUT=[C0,C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14]
NM={'N':('FFFFFF','FFD21F'),'P':('BFE0FF','6FBBFF'),'D':('FFC2B8','FF4B2B'),'M':('D6FFD9','5FE38A'),'B':('FFFFFF','FF4B2B')}
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.45):continue
        if ch[0][3] in('h1','s1','c2'):return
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
def frame(t):
    ov=None;ex=1.4;sh=0;b=(.012*math.sin(t*1.9),.010*math.sin(t*2.7))
    h=lambda P:shade('hall',t,P)*1.55;tm=lambda:f'{int((t+128)//60):02}:{int((t+128)%60):02}'
    fr=None;kn=lambda K,q:sum(q*math.exp(-(t-k)*13) for k in K if t>=k)
    if t<C1:
        u=t;fr=face(t,1.06+.15*eo(u/1.5)+.03*u,1.3*(.2 if .16<u<.22 or .62<u<.66 else 1)*(1-.05*math.sin(u*37)),2*math.sin(u*31),2*math.sin(u*27))
        def ov(c):
            g=C.LinearGradient(0,1040,0,1920);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(.45,0,0,0,.70);g.add_color_stop_rgba(1,0,0,0,.95);c.set_source(g);c.paint();m=wt('my','h1')-.05;ct_(c,'THIS IS',1440,230,'FFFFFF',k=1+.10*max(0,1-u/.12));u>m and ct_(c,'MY FUNERAL',1690,212,'FF2E16',k=1+.18*max(0,1-(u-m)/.12))
        sh=10*math.exp(-u*7)
    elif t<C2:
        u=t-C1;a=h([b[0],1.6+b[1],2.6+u*.15,.0,-.09,.62,.5,1.4,1,0,0,0,0,0])*1.1
        def ov(c):phone(c,550,900-50*eo(u/.3),1.12,-.06,tm(),'call',t,.6)
    elif t<C3:u=t-C2;fr=hole(im('cover')**1.1*1.5,t,1.,float(1.75+.09*u),np.float32(6*math.sin(t*2)),235,R0=500,cy=800);sh=kn(KN,14)
    elif t<C4:
        u=t-C3;q=eo(u/.85);P=[.04,.62-.10*ei(u/1.6),5.15+.10*u,0,-.36,.50,.42,1.6,1,0,0,0,.03,0];a=h(P)*1.35;_,o,m,D=onfloor(a,P,.03,DOOR+.34-.86*q,.56,.751,.16*q);cut=960-(.014-P[1]);dz=DOOR-P[2];yb=960-(((-P[1]+.02)*math.cos(P[4])-dz*math.sin(P[4]))/(dz*math.cos(P[4])+(-P[1]+.02)*math.sin(P[4])))/P[5]*540
        m=m*(yy>yb);li=(.55+.8*np.exp(-np.maximum(yy-yb,0)/260))[...,None]*np.float32([.80,.95,1.10]);a=np.ascontiguousarray((a*(1-m[...,None])+(o**2.2*.75*li)*m[...,None]).astype(np.float32))
    elif t<C5:u=t-C4;fr=pic(t,'grave0',600,1000,.68+.03*u+.25*(1-eo(u/.35)),-.05+.02*u);
    elif t<C6:u=t-C5;fr=face(t,1.0+.045*u,eo(u/.35)*(1-.03*math.sin(t*5)),3*math.sin(t*.9),3*math.sin(t*.7),'soft',1.05)
    elif t<C7:
        u=t-C6;y_=t-NM_;T=NM_-C6;z=lp(.95,1.75,ei(u/T))+(.55*eo(y_/.18)+.05*y_ if y_>0 else 0);fr=pic(t,'grave0',580,lp(620,845,ei(u/T)),z,-.03+.012*u,1.05);sh=12*math.exp(-y_*7) if y_>0 else 0;sh+=kn(KD,10)
    elif t<C8:u=t-C7;fr=face(t,1.22+.05*u,(1-.03*math.sin(t*5)),3*math.sin(t*.9),3*math.sin(t*.7)+20,'soft',1.05)
    elif t<C9:u=t-C8;a=h([.10,.42,5.3+u*.20,-.03,-.01,.40,.05,1.7,1,0,0,0,.05*math.sin(t*1.2),0])*.75
    elif t<C10:u=t-C9;q=ei((u/(C10-C9)-.5)/.5);fr=pic(t,'grave1',lp(560,700,q),lp(1000,560,q),lp(.68,1.25,q),-.03+.02*u)
    elif t<C11:
        u=t-C10;k=C11-C10;st=0 if u<.55 else 1 if u<e_('a4')-C10+.12 else 2;f_=u-(0,.55,e_('a4')-C10+.12)[st]
        fr=crop(t,'grave2',*((735,525),(715,600),(690,540))[st],(1.5,2.1,3.3)[st]*(1+.05*f_),L=(1,1,.92)[st]*(1-.5*math.exp(-f_*20)),rot=(.0,-.02,.03)[st]);sh=9*math.exp(-f_*9)
    elif t<C12:
        u=t-C11;fr=face(t,1.02+.40*eo(u/.16)+.12*u,1.35*(1-.45*(math.sin(t*43)>.7)),8*math.sin(t*61),40+7*math.sin(t*53),'scare',.95);sh=32*math.exp(-u*6)
        def ov(c):t>s_('s1')-.05 and ct_(c,'TURN AROUND!',1690,178,'FF2E16',k=1+.25*max(0,1-(t-s_('s1')+.05)/.14))
    elif t<C14:
        u=t-C12;fl_=t-C13;fr=split(t,u,(1,1) if fl_<0 else ((1,.25) if math.sin(fl_*24)>0 else (.25,1)) if fl_<.55 else (.8,.8));sh=7*math.exp(-u*7)+(8*math.exp(-fl_*7) if fl_>0 else 0)
        def ov(c):
            g=C.LinearGradient(0,0,0,1920)
            for o,q in((0,.85),(.24,.35),(.34,0),(.62,0),(.80,.75),(1,.95)):g.add_color_stop_rgba(o,0,0,0,q)
            c.set_source(g);c.paint();ct_(c,'ONE ANNA IS DEAD',430,150,'FFFFFF',k=back(u/.2+.5));tags(c,1)
            if fl_>0:ct_(c,'WHICH ONE?',1690,235,'FFD21F',k=back(fl_/.2+.4))
    else:
        u=t-C14;fr=split(t,1+u,(.8,.8));sh=kn(KE,12)
        def ov(c):
            g=C.LinearGradient(0,0,0,1920)
            for o,q in((0,.85),(.24,.35),(.34,0),(.58,.1),(.70,.85),(1,.95)):g.add_color_stop_rgba(o,0,0,0,q)
            c.set_source(g);c.paint();ct_(c,'WHO IS DEAD?',440,190,'FFD21F',k=back(u/.2+.5));tags(c,1+.05*math.sin(t*7))
            if u>.55:
                k=back((u-.55)/.25)*(1+.012*math.sin(t*6));c.save();c.translate(540,1500);c.scale(k,k);rr(c,-440,-118,880,236,34);c.set_source_rgba(.80,.06,.04,.96);c.fill();c.restore();ct_(c,'PART 5',1498,118,'FFFFFF',k=k,st=0);ct_(c,'COMING SOON',1594,82,'FFFFFF',k=k,st=0)
    f=post(a,ex,int(t*FPS),.045,.55,.55) if fr is None else fr;f=np.ascontiguousarray(f);c=C.Context(surf(f))
    if ov:ov(c)
    del c
    if sh>.5:
        q=np.random.default_rng(int(t*FPS));dx,dy=q.uniform(-sh,sh,2);z=1+sh/260;f=cv2.warpAffine(f,np.float32([[z,0,dx+540*(1-z)],[0,z,dy+960*(1-z)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    f=np.ascontiguousarray(f);c=C.Context(surf(f));caps(c,t)
    if C3<t<C14:
        al=cl((t-C3)/.4)*.92;pop(c);c.set_font_size(36);tx='3:03 AM   |   PART 4';w=c.text_extents(tx)[4];rr(c,540-w/2-28,168,w+56,60,30);c.set_source_rgba(0,0,0,.55*al);c.fill();c.move_to(540-w/2,210);c.set_source_rgba(1,1,1,al);c.show_text(tx)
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
