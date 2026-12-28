from core import *
import cairocffi as C,math,sys,subprocess,os
from tl import S,CH,END,wt
W,H,FPS=1080,1920,30
cl=lambda x:max(0.,min(1.,x))
eo=lambda x:1-(1-cl(x))**3
ei=lambda x:cl(x)**2*(3-2*cl(x))
lp=lambda a,b,k:a+(b-a)*k
back=lambda x:1+2.2*(cl(x)-1)**3+1.2*(cl(x)-1)**2
hx=lambda s,a=1:tuple(int(s[i:i+2],16)/255 for i in(0,2,4))+(a,)
def surf(a):return C.ImageSurface.create_for_data(memoryview(a).cast('B'),C.FORMAT_RGB24,W,H)
def word(c,t,x,y,s,col,a=1,st=.13):
    c.select_font_face('Anton');c.set_font_size(s);c.move_to(x,y);c.text_path(t);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.9*a);c.set_line_width(s*st);c.stroke_preserve();c.set_source_rgba(*hx(col,a));c.fill()
def ctext(c,t,y,s,col='FFFFFF',a=1,st=.13):
    c.select_font_face('Anton');c.set_font_size(s);w=c.text_extents(t)[4];word(c,t,540-w/2,y,s,col,a,st)
def small(c,t,y,s=40,a=1):
    c.select_font_face('Poppins',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(s);w=c.text_extents(t)[4];c.move_to(540-w/2,y);c.text_path(t);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(0,0,0,.7*a);c.set_line_width(8);c.stroke_preserve();c.set_source_rgba(1,1,1,a);c.fill()
KEY={'NEVER','THIRD','AWAKE','GIFT','STARS','DREAMS','GONE','SLEEP','BRAIN','JELLYFISH','BILLION','EIGHT','DISAPPEAR','MISSING','WHY'}
COL=dict(l5='FF8A3C',l7='9FC4FF',l8='9FC4FF',l9='FFB3E0',l10='FFB3E0',l11='7FE8FF',l12='7FE8FF',l13='9FC4FF')
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END-.25
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.45):continue
        if ch[0][3]=='l1':break
        ac=COL.get(ch[0][3],'FFC93C')
        k=.88+.12*back((t-ch[0][0]+.04)/.16);ws=[w[2].upper().rstrip(',').replace('...','') for w in ch];sz=120;c.select_font_face('Anton');c.set_font_size(sz);wd=[c.text_extents(w)[4] for w in ws];sp=30;tot=sum(wd)+sp*(len(ws)-1);sc=min(1.12 if len(ws)<3 else 1,900/tot)
        c.save();c.translate(540,1400);c.scale(k*sc,k*sc);x=-tot/2
        for w,(a,b,*_),d in zip(ws,ch,wd):
            on=a-.03<=t<b+.02 or (t>=b and w.strip('.?,') in KEY);word(c,w,x,0,sz,ac if on else 'FFFFFF',1 if t>a-.12 else .45);x+=d+sp
        c.restore();return
    if t<S['l2'][0]-.05: # hook
        o=cl((S['l2'][0]-.05-t)/.12)
        for tx,y,s,t0,col in(('YOU WILL',300,136,.10,'FFFFFF'),('NEVER SLEEP',500,200,NV-.03,'FFC93C'),('AGAIN',672,150,wt('again','l1')-.03,'FFFFFF')):
            q=back((t-t0)/.18)
            if t>=t0:c.save();c.translate(540,y);c.scale(lp(1.35,1,q),lp(1.35,1,q));c.translate(-540,-y);ctext(c,tx,y,s,col,cl((t-t0)/.08)*o);c.restore()
def panel(c,top,big,col,a=1):
    small(c,top,205,50,a);ctext(c,big,375,156,col,a)

NV=wt('never','l1');A0=2.2;L0=4.72;L1=wt('more','l3')-.12;C0=9.12;C1=wt('looks','l4')-.05;D0=13.5;D1=wt('in','l5')-.1;W0=20.88;G0=24.05;G1=wt('stars','l7')-.35;B0=28.1;M0=30.8;M1=32.42;GN=wt('gone','l10');X0=35.92;X1=wt('evolution','l11')-.1;J0=41.52;J1=wt('and','l12')-.08;N0=45.6;E0=48.15
CUT=[A0,L0,L1,C0,C1,D0,D1,W0,G0,G1,B0,M0,M1,X0,X1,J0,J1,N0,E0]
def frame(t):
    ex=1;sh=0;ov=None;gr=.018
    if t<A0: # the eye snaps open
        k=(t-NV+.02)/.13;op=1.07*eo(k) if k<1.4 else 1+.07*math.exp(-(t-NV-.16)*9);u=max(0,t-NV)
        if k<=0:op=.012*math.sin(t*40)**2
        a=shade('eye',t,[.03*math.sin(t*.8),-.17,1.0+.10*ei(u/1.7)+.05*math.exp(-u*8)*(u>0),op,.52-.22*ei((u-.08)/.45)+.012*math.sin(t*5),lp(.55,1.05,cl(k)),0,.25+.6*ei((u-.25)/1.1),.05*math.sin(max(0,u-.5)*2.2)*(u>.5),0,0]);sh=15*math.exp(-abs(t-NV-.05)*7)*(t>NV-.05);ex=1.05
    elif t<L0: # city wakes up
        u=t-A0;a=shade('city',t,[.5+.10*u,4.4-.35*u,-5+1.15*u,.05-.02*u,-.36+.045*u,.72,-1+7.6*ei(u/2.1)+3.5*u,.80,0,.55,lp(.18,.75,ei(u/2.2)),.6,.7,.5,9.5,0]);ex=1.12
    elif t<C0: # a third of the lights
        u=t-L0;g=ei((t-wt('third','l3')+.25)/2.2)
        if t<L1:P=[1.0+.16*u,.17,.05+.10*u,g*1.15,.60-.012*u]
        else:w=t-L1;P=[2.7+.12*w,.06+.02*w,.10+.22*w,.62+.7*ei(w/1.5),.40]
        a=shade('lant',t,P);ex=1.15
        if t>L1:ov=lambda c:panel(c,'EXTRA TIME AWAKE',f'+{int(24*eo((t-L1)/1.5)+.01)} YEARS','FFC93C',cl((t-L1-.05)/.2))
    elif t<D0: # 3 am, 3 pm
        u=t-C0;dy=t>=C1;a=shade('city',t*1.0,[.012*math.sin(u),.40+.012*u,-3+.95*u,.02*math.sin(u*.7),.12,.74,99,.68,float(dy),.0,1.0,.9,.95,0,0,.8 if not dy else .25]);ex=1.22 if dy else .95
        if dy:ex*=1+1.3*math.exp(-(t-C1)*6)
        ov=lambda c:panel(c,'SAME STREET','3:00 PM' if dy else '3:00 AM','FFFFFF' if dy else 'FFC93C')
    elif t<W0: # the body burns
        if t<D1:u=t-D0;b=lp(.10,.95,ei((t-wt('powers','l5')+.3)/1.0));P=[.55-.10*u,b,.92+.035*u,.14,.62]
        else:u=t-D1;b=1;P=[-.45+.09*u,1,1.42+.03*u,-.38+.0*u,.62]
        a=shade('bodyS',t,P);ex=1.08;q=wt('third','l5')
        if t>q-.45:ov=lambda c:panel(c,'ENERGY BURNED OVERNIGHT',f'+{int(32*eo((t-q+.45)/1.3)+.01)}%','FF8A3C',cl((t-q+.45)/.2))
    elif t<G0: # harvest that never stops
        u=t-W0;a=shade('wheat',t,[.55*u,1.1,.28-.05*u,1.0+.10*math.sin(t*3),0]);ex=1.12
        ov=lambda c:panel(c,'EVERY DAY. EVERY NIGHT.','8 BILLION','FFC93C',cl((t-wt('eight','l6')+.1)/.2)) if t>wt('eight','l6')-.1 else None
    elif t<B0: # stars fade
        k=ei((t-wt('stars','l7')+.5)/2.2)
        if t<G1:u=t-G0;P=[.5,2.6+.12*u,-3+.2*u,-.02,.30+.02*u,.75]
        else:u=t-G1;P=[.5,2.9,-2,.10-.03*u,.50-.012*u,.62]
        a=shade('city',t,P+[99,.85,0,1-.97*k,lp(.22,1.15,k),.9,.8,0,0,0]);ex=1.12
    elif t<M0: # the empty bed
        u=t-B0;a=shade('bed',t,[.62-.07*u,1.28-.03*u,-1.95+.20*u,-.14+.012*u,-.12,.55,1.05,1]);ex=1.25*(1-.0*u)
    elif t<X0: # dreams
        lf=1-ei((t-GN+.05)/.85);u=t-M0
        if t<M1:P=[-.25+.05*u,1.62,-.9+.25*u,.03,.13-.01*u,.64,1,.4+u,.95]
        else:w=t-M1;P=[.25+.05*w,1.95+.05*w,1.35+.30*w,.02-.02*w,.17,.66,lf,2.0+w,.95*(1-ei((t-GN+.5)/.45))+.0]
        a=shade('dream',t,P);ex=1.0*(1+.9*math.exp(-u*3.2))*(cl(lf*6) if lf<.17 else 1)
    elif t<J0: # deep time
        q=wt('five','l11')
        if t<X1:u=t-X0;a=shade('jelly',t*1.0+4,[12,0,0,0,.55-.17*u,1,lp(.3,1,eo(u/1.0)),1]);a*=np.float32([.62,1.10,1.0]);ex=lp(.5,1.1,eo(u/.8))
        else:u=t-X1;a=shade('jelly',t+31,[17,.30,-.38+.03*u,-.05+.05*u,-.35-.05*u,1.05,.95,0])*np.float32([1.0,.52,1.5]);ex=1.2
        if t>q-.1:ov=lambda c:panel(c,'YEARS OF EVOLUTION',f'{int(5e8*eo((t-q+.1)/1.5)/1e6)*1000000:,}','7FE8FF',cl((t-q+.1)/.2))
    elif t<N0: # the sleeper without a brain
        if t<J1:u=t-J0;P=[6,.46+.035*u,.03,.30+.03*u,0,1,.8,0]
        else:u=t-J1;P=[4,1.02+.05*u,.06,-.12+.02*u,.3,1,.62,0]
        a=shade('jelly',t+7,P);ex=1.08
    elif t<E0: # the lights go out, the sky comes back
        u=t-N0;k=ei(u/2.1);a=shade('city',t,[.5,3.1+.10*u,-3.4+.15*u,.02,.30+.05*u,.75,26-28*k,.8,0,k*1.05,lp(.9,.05,k),.9,.8,.5,9,0]);ex=1.12
    else: # the eye closes
        u=t-E0;cz=wt('close','l14');k=ei((t-cz-.05)/1.15);op=lp(.93,0,k)+.0
        a=shade('eye',t,[0,-.02,1.02+.02*u,max(0,op),.40+.06*k,.86-.10*k,1,0,0,-.06*k,1.0]);ex=1.02*(1-ei((t-END+.62)/.55))
    f=post(a,ex,int(t*FPS),gr)
    if sh>.5:
        q=np.random.default_rng(int(t*FPS));dx,dy=q.uniform(-sh,sh,2);z=1+sh/350;f=cv2.warpAffine(f,np.float32([[z,0,dx+540*(1-z)],[0,z,dy+960*(1-z)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    f=np.ascontiguousarray(f);c=C.Context(surf(f))
    if ov:ov(c)
    caps(c,t);del c
    b=max([0]+[c for c in CUT if c<=t]);f=f[...,:3]
    if b in(M0,) and t-b<.16:f=cv2.addWeighted(f,1,np.full_like(f,255),.5*(1-(t-b)/.16),0)
    return cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
COVER=cv2.imread('cover.png') if os.path.exists('cover.png') else None
if __name__=='__main__':
    if sys.argv[1]=='still':
        fs=[cv2.resize(frame(float(x)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];n=7;fs+=[fs[0]*0]*(-len(fs)%n);cv2.imwrite('sheet.jpg',np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)])[...,::-1],[1,88])
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset veryfast -threads 2 -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write((COVER[...,::-1] if f<3 and COVER is not None else frame(f/FPS)).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
