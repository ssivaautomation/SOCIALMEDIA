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
KN=[S['a5'][1]+x for x in(.75,1.02,1.29)]
KN0=[wt('also','a1')+x for x in(.55,.80,1.05)]
s_=lambda k:S[k][0];e_=lambda k:S[k][1]
C1=wt('she',"a1")-.12;C2=s_('a2')-.45;C3=wt("you're",'a2')-.15;C4=e_('a2')+.35;C5=s_('a3')-.2;C6=s_('a4')-.2;C7=KN[0]-.22;C8=s_('a6')+.0;C9=s_('a7')-.25;C10=s_('a7b')-.35;C11=s_('a8')-.3;C12=s_('a9')-.55;C13=s_('b1')-.35;C14=s_('b2')-.3;C15=s_('b3')-.25;C16=wt("don't",'b3')-.12;C17=s_('b4')-.35;C18=s_('b4b')-.3;C19=e_('b4b')+.30;C20=s_('b5')-.18;C21=e_('b5')+.35;C22=VO+.15
CUT=[C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,C14,C15,C16,C17,C18,C19,C20,C21,C22]
NM={'N':('FFFFFF','FFD21F'),'P':('BFE0FF','6FBBFF'),'D':('FFC2B8','FF4B2B'),'B':('FFFFFF','FF4B2B')}
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.45):continue
        if ch[0][3]=='a1':return
        who=WHO[ch[0][3]];base,act=NM[who];ws=[w[2].upper().rstrip(',') for w in ch];sz=108;c.select_font_face('Anton');c.set_font_size(sz);wd=[c.text_extents(w)[4] for w in ws];sp=27;tot=sum(wd)+sp*(len(ws)-1);sc=min(1.15 if len(ws)<3 else 1,930/tot);k=.93+.07*back((t-ch[0][0]+.04)/.16)
        if who!='N':
            lab={'P':'ANNA, ON THE PHONE','D':'ANNA, AT THE DOOR','B':'BOTH'}[who];col=act;pop(c);c.set_font_size(38);w=c.text_extents(lab)[4];rr(c,540-w/2-26,1216,w+52,62,31);c.set_source_rgba(*hx(col,.95));c.fill();c.move_to(540-w/2,1261);c.set_source_rgb(.03,.03,.05);c.show_text(lab)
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
    ov=None;ex=1.4;sh=0;b=(.012*math.sin(t*1.9),.010*math.sin(t*2.7));PH=.55
    h=lambda P,**k:shade('hall',t,P)*1.55;tm=lambda:f'{int(max(0,t-C5)//60):02}:{int(max(0,t-C5)%60):02}'
    if t<C1:
        u=t;a=h([b[0],1.6+b[1],1.6+u*.15,.02*math.sin(t),-.10,.62,.42,1,1,0,0,0,0,0]);
        def ov(c):phone(c,560,1560-40*eo(u/.3),.92,-.07,'00:47','call',t,.6);q=back(u/.2+.6);ct_(c,'YOUR WIFE IS',330,170,'FFFFFF',k=q);ct_(c,'ON THE PHONE',530,170,'6FBBFF',k=q)
    elif t<C2:
        u=t-C1;a=h([b[0],1.6+b[1],3.9+u*.5,0,-.12,.60,.25,1.25,1,shake(t,KN0),0,0,.0,0]);sh=sum(9*math.exp(-(t-k)*14) for k in KN0 if t>=k)
        def ov(c):ct_(c,"SHE'S ALSO",330,170,'FFFFFF');(t>wt('knocking','a1')-.05) and ct_(c,'AT YOUR DOOR',530,170,'FF4B2B',k=back((t-wt('knocking','a1')+.05)/.18))
    elif t<C3:a=clockshot(t,1+.05*(t-C2));ex=1.25
    elif t<C4:
        u=t-C3;f=max(0,math.exp(-abs(u-.35)*9)+.7*math.exp(-abs(u-.62)*14));a=h([b[0],1.6+b[1],.7+u*.1,0,-.09,.64,0,.0,0,0,.10+1.5*f,0,0,0]);ex=1.7
    elif t<C5:
        a=clockshot(t,1.05)*.16;sh=5*(math.sin(t*22)>0)
        def ov(c):phone(c,540,790,1.18,.03*math.sin(t*60),'','ring',t,0,False)
    elif t<C6:
        u=t-C5;a=clockshot(t,1.05)*.10
        def ov(c):phone(c,550,770+8*math.sin(t*1.7),1.16+.02*u,-.05+.01*math.sin(t),tm(),'call',t,lvl(t))
    elif t<C7:
        u=t-C6;a=framed(t,1.0+.045*u);ex=1.35
    elif t<C8:
        u=t-C7;a=h([b[0],1.6+b[1],2.4,0,-.11,.60,.20,1.2,cl((t-C7)*4),shake(t,KN),0,0,0,0]);sh=sum(16*math.exp(-(t-k)*13) for k in KN if t>=k)
    elif t<C9:u=t-C8;a=h([b[0],1.5+b[1],3.4+u*.32,0,-.15,.56,.22,1.25,1,0,0,0,.03*math.sin(t*1.1),0])
    elif t<C10:u=t-C9;a=h([b[0]*.5,.42,4.4+u*.22,0,.02,.46,.10,1.35,1,0,0,0,.05*ei((u-.7)/.5),0])
    elif t<C11:
        u=t-C10;a=h([b[0],1.6+b[1],3.2,.03,-.10,.62,.5,1,1,0,0,0,.05,0])
        def ov(c):phone(c,555,960-30*eo(u/.35),1.02,-.05,tm(),'call',t,.05)
    elif t<C12:
        u=t-C11;T=C12-C11;k=ei(u/T);z=lp(3.3,6.72,k);bb=abs(math.sin(t*5.2))*.028*(1-k);a=h([.015*math.sin(t*5.2)*(1-k),1.6-.065*k+bb,z,0,lp(-.10,-.012,k),lp(.60,.34,k),.55*(1-.96*k),1.05,1,0,0,0,.05,0]);a=a*(1-ei((u-T+.28)/.26))
    elif t<C13:
        u=t-C12;L_=eo(u/.5)*fl(t);a=shade('peep',t,[1.85,0,L_,0,.006*math.sin(t*1.2),.45,0,1,1.05]);ex=1.75
    elif t<C14:
        u=t-C13;a=h([b[0],1.55+b[1],5.9,.0,-.10,.62,.42,1,1,0,0,0,.05,0])
        def ov(c):phone(c,545,775,1.12+.03*u,-.04,tm(),'call',t,lvl(t))
    elif t<C15:u=t-C14;a=shade('peep',t,[1.22,.42*ei((u-.75)/1.1),fl(t,.8),.12*ei((u-1.2)/.5),0,.45,0,1,1.05]);ex=1.75
    elif t<C16:
        u=t-C15;a=h([b[0],1.55+b[1],5.4,.0,-.10,.62,.42,1,1,0,0,0,.05,0])
        def ov(c):phone(c,545,775+6*math.sin(t*2),1.10+.035*u,-.04,tm(),'call',t,lvl(t))
    elif t<C17:u=t-C16;a=h([.22,1.18,5.98+u*.05,.13,-.12,.42,.42,1.1,1,0,0,.10*ei((u-.5)/.3)*(1+.3*math.sin(t*30)),.0,0])
    elif t<C18:u=t-C17;a=shade('peep',t,[lp(.92,.80,ei(u/2.4)),.42+.14*ei((u-.6)/1.6),fl(t),.55,.0,.45,.0,1,1.05]);ex=1.75
    elif t<C19:u=t-C18;a=h([0,.30,5.0+u*.10,0,.02,.44,.05,1.3,1-ei((u-1.35)/.25),0,0,0,.05,0])
    elif t<C20:
        u=t-C19;L_=(.9 if u<.32 else 0.0 if u<.52 else .85 if u<.66 else .0);a=shade('peep',t,[1.2,0,L_,0,0,.45,0,0,1.05]);ex=1.75
    elif t<C21:
        u=t-C20;L_=.95*(1-.55*(math.sin(t*43)>.5));a=shade('peep',t,[lp(.50,.43,ei(u/1.4)),-.10+.05*math.sin(t*23),L_,1.0,.004*math.sin(t*61),.45,0,1,1.05]);ex=1.9;sh=20*math.exp(-u*3)+4
    elif t<C22:u=t-C21;a=h([.23,1.16,6.02+.06*u,.13,-.12,.40,.45,1.2,1,.004*math.sin(t*50),0,.62*ei((u-.15)/.8),0,0]);sh=2
    else:
        u=t-C22;a=h([0,1.6,3.0+.12*u,0,-.10,.60,.0,1.15,1,shake(t,[C22+2.6,C22+2.85,C22+3.1]),0,0,0,0])*(.55);sh=sum(12*math.exp(-(t-k)*13) for k in(C22+2.6,C22+2.85,C22+3.1) if t>=k)
        def ov(c):
            q=back(u/.22);ct_(c,'WHO IS THE REAL ANNA?',400,104,'FFFFFF',k=q)
            if u>.45:ct_(c,'PHONE',610,170,'6FBBFF',x=275,k=back((u-.45)/.2));ct_(c,'DOOR',610,170,'FF4B2B',x=825,k=back((u-.65)/.2));ct_(c,'OR',590,84,'FFFFFF',x=572,k=back((u-.55)/.2))
            if u>1.1:
                k=back((u-1.1)/.25)*(1+.012*math.sin(t*6));c.save();c.translate(540,1320);c.scale(k,k);rr(c,-440,-118,880,236,34);c.set_source_rgba(.80,.06,.04,.96);c.fill();c.restore();ct_(c,'PART 2',1318,118,'FFFFFF',k=k,st=0);ct_(c,'COMING SOON',1414,82,'FFFFFF',k=k,st=0)
            if u>1.7:ct_(c,'Follow so you don\'t miss it',1530,46,'FFFFFF',cl((u-1.7)*4),f='P')
    f=post(a,ex,int(t*FPS),.045,.55,.55);f=np.ascontiguousarray(f);c=C.Context(surf(f))
    if ov:ov(c)
    del c
    if sh>.5:
        q=np.random.default_rng(int(t*FPS));dx,dy=q.uniform(-sh,sh,2);z=1+sh/260;f=cv2.warpAffine(f,np.float32([[z,0,dx+540*(1-z)],[0,z,dy+960*(1-z)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    f=np.ascontiguousarray(f);c=C.Context(surf(f));caps(c,t)
    if C2<t<C22:
        al=cl((t-C2)/.4)*.92;pop(c);c.set_font_size(36);tx='3:03 AM   |   PART 1';w=c.text_extents(tx)[4];rr(c,540-w/2-28,168,w+56,60,30);c.set_source_rgba(0,0,0,.55*al);c.fill();c.move_to(540-w/2,210);c.set_source_rgba(1,1,1,al);c.show_text(tx)
    del c;f=f[...,:3]
    if t>END-.2:f=cv2.convertScaleAbs(f,alpha=cl((END-t)/.2))
    return cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
if __name__=='__main__':
    if sys.argv[1]=='still':
        fs=[cv2.resize(frame(float(x)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];n=7;fs+=[fs[0]*0]*(-len(fs)%n);cv2.imwrite('sheet.jpg',np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)])[...,::-1],[1,88])
    elif sys.argv[1]=='cuts':print(END,[round(float(x),2) for x in CUT],KN)
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset veryfast -threads 2 -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f/FPS).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
