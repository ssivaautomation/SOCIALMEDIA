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
KEY={'SUN','EARTH','MOON','JUPITER','DARKNESS','GONE','ICE','LIFE','FREEZER','BLACK','DISAPPEARED','EIGHT'}
def caps(c,t):
    for i,ch in enumerate(CH):
        nx=CH[i+1][0][0] if i+1<len(CH) else END-.25
        if not ch[0][0]-.04<=t<min(nx-.04,ch[-1][1]+.45):continue
        if ch[0][3]=='l1':break
        ac='FF8A3C' if ch[0][3] in('l11','l13') else '7FD4FF' if ch[0][3] in('l6','l9','l10') else 'FFC93C'
        k=.88+.12*back((t-ch[0][0]+.04)/.16);ws=[w[2].upper().rstrip(',').replace('...','') for w in ch];sz=120;c.select_font_face('Anton');c.set_font_size(sz);wd=[c.text_extents(w)[4] for w in ws];sp=30;tot=sum(wd)+sp*(len(ws)-1);sc=min(1.12 if len(ws)<3 else 1,900/tot)
        c.save();c.translate(540,1400);c.scale(k*sc,k*sc);x=-tot/2
        for w,(a,b,*_),d in zip(ws,ch,wd):
            on=a-.03<=t<b+.02 or (t>=b and w.strip('.?,') in KEY);word(c,w,x,0,sz,ac if on else 'FFFFFF',1 if t>a-.12 else .45);x+=d+sp
        c.restore();return
    if t<S['l2'][0]-.05: # hook
        a=wt('disappeared','l1');o=cl((S['l2'][0]-.05-t)/.12)
        for tx,y,s,t0,col in(('THE SUN JUST',330,176,-.4,'FFFFFF'),('DISAPPEARED',540,206,a-.03,'FFC93C')):
            q=back((t-t0)/.2)
            if t>=t0:c.save();c.translate(540,y);c.scale(lp(1.35,1,q),lp(1.35,1,q));c.translate(-540,-y);ctext(c,tx,y,s,col,cl((t-t0)/.08)*o);c.restore()
def panel(c,top,big,col,a=1):
    small(c,top,205,50,a);ctext(c,big,375,156,col,a)
B0=4.52;BLK=S['l4'][1]+.14;N0=13.55;J0=17.92;E0=22.62;F0=29.82;G0=34.6;H0=39.5;I0=45.4;K0=47.58
E1=wt('planet','l8')-.25;MO=wt('goes','l6');J1=wt('won',"l7")-.15;G1=wt('oceans','l10')-.2;F1=wt('average','l9')+.15;N1=wt('seconds','l6')-.12;B1=wt('its','l3')-.15
CUT=[2.3,B0,B1,N0,N1,J0,J1,E0,E1,F0,F1,G0,G1,H0,I0,K0]
def frame(t):
    ex=1;sh=0;ov=None;gr=.02;hx_=0
    d1,d2=math.sin(t*.9)*.004,math.sin(t*1.3+1)*.004
    if t<2.3:
        v=ei((t-.35)/1.45);fl=math.exp(-max(0,t-1.82)*7)*(t>=1.82)*2.2+.9*ei((t-1.3)/.5)*(t<1.82);ring=cl((t-1.82)/1.0) if t>1.82 else 0
        I=1.0 if t<1.82 else 0;R=1.02+.03*t-.0*v;R*=1-.55*eo((t-1.62)/.2) if t>1.62 else 1
        a=shade('sunS',t*1.6,[d1,.14+d2,R,v,I if I else .0,.0,-.98,.36+.012*t,-60-t*2,fl,ring,.35+.65*(t>1.8)]);sh=22*math.exp(-abs(t-1.86)*4)+3*v
        if t>=1.82:
            a+=shade('globe',t,[0,-.98,.36+.012*t,-60-t*2,.25,0,.35,1.5,.05,.05,.8,-.55,0,0,0,0])*1.0
    elif t<B0:
        u=t-2.3;a=shade('globe',t,[.10-.02*u,.12,.86+.05*u,105-u*3,.02,0,1,1.7,.05,-.80,.35,.42,.9,0,u*.01,0])
    elif t<BLK:
        k=(t-B0)/(BLK-B0);left=500*(1-k)
        if t<B1:u=t-B0;P=[.0+u*.05,.34+u*.03,-6+u*.45,.02,.17+.004*u,.74]
        else:u=t-B1;P=[-.35+u*.03,.20,-2.4+u*.28,.10,.12,.50-.012*u]
        a=shade('land',t,P+[.12,.34,1,0,0,-2,0]);ex=.86;ov=lambda c:panel(c,'SUNLIGHT LEFT',f'{int(left//60)}:{int(left%60):02}','FFC93C' if left>60 else 'FF5A3C')
    elif t<N0:
        u=t-BLK;q=ei((u-.75)/1.7);P=[-.3,.20,-1.6,.05,.17+.02*q,.62]
        a=shade('land',t,P+[.12,.34,0,0,0,-2,q*.8,q*.8])
        if u<.2:a+=np.float32([.5,.7,1.])*math.exp(-u*22)*.5;
    elif t<J0:
        m=1-ei((t-MO)/.32)
        if t<N1:u=t-N0;P=[-.3,.22,-1.6+u*.1,-.10,.34+.03*u,.62];z=.0
        else:u=t-N1;P=[-.3,.30,-1.2,-.285,.60,.27-.012*u]
        a=shade('land',t,P+[.12,.34,0,0,0,m,1,1]);ex=1.1
    elif t<E0:
        if t<J1:u=t-J0;P=[.10-.03*u,.12,.80+.05*u,.55+u*.05,1,.9,-.70+.02*u,-.95,.085]
        else:u=t-J1;P=[-.42-.02*u,.62,1.75+.05*u,.10+u*.04,1.05,.6,5,5,.1]
        a=shade('jupS',t,P)
        if t>J1:ov=lambda c:panel(c,"JUPITER'S LIGHT LASTS",'70+ MINUTES','FFC93C',cl((t-J1-.1)/.25))
    elif t<E1:
        u=t-E0;T=E1-E0;a=shade('globe',t,[9,9,.01,0,0,0,0,0,0,0,0,1,1,0,.3+u*.01,0]);br=wt('nothing','l8')-E0+.1
        def ov(c):
            cx,cy,A,B=500,900,400,170;w0=2.6;th=lambda s:-1.1+s*w0*.62
            pos=lambda s:(cx+A*math.cos(th(s)),cy+B*math.sin(th(s)))
            f=1-ei((u-br)/.4);c.save();c.set_line_width(5)
            for w_,al in((22,.10),(10,.22),(4,.95)):
                c.save();c.translate(cx,cy);c.scale(A,B);c.arc(0,0,1,0,7);c.restore();c.set_line_width(w_);c.set_source_rgba(1,.78,.3,al*(.12+.88*f));c.stroke()
            g=C.RadialGradient(cx,cy,0,cx,cy,150);g.add_color_stop_rgba(0,1,.6,.2,.0+.5*f*0);g.add_color_stop_rgba(1,1,.5,.1,0);c.set_source(g);c.paint()
            c.set_dash([10,12]);c.set_line_width(3);c.arc(cx,cy,34,0,7);c.set_source_rgba(1,.6,.3,.75);c.stroke();c.set_dash([])
            if u<br:x,y=pos(u);r=26
            else:
                x0,y0=pos(br);x1,y1=pos(br+.01);dx,dy=(x1-x0)/.01,(y1-y0)/.01;s=u-br;x,y=x0+dx*s,y0+dy*s;r=26+s*14
                for w_,al in((26,.12),(12,.3),(5,1)):c.move_to(x0,y0);c.line_to(x,y);c.set_line_width(w_);c.set_source_rgba(.45,.8,1,al);c.stroke()
            g=C.RadialGradient(x,y,0,x,y,r*3.2);g.add_color_stop_rgba(0,.4,.75,1,.8);g.add_color_stop_rgba(1,.2,.5,1,0);c.set_source(g);c.arc(x,y,r*3.2,0,7);c.fill()
            g=C.RadialGradient(x-r*.3,y-r*.35,r*.1,x,y,r);g.add_color_stop_rgba(0,.75,.93,1,1);g.add_color_stop_rgba(.6,.16,.45,.85,1);g.add_color_stop_rgba(1,.03,.1,.3,1);c.set_source(g);c.arc(x,y,r,0,7);c.fill();c.restore()
            small(c,'NO SUN',cy+100,44,.9)
    elif t<F0:
        u=t-E1;q=eo(u/1.2);a=shade('globe',t,[.05*math.sin(u*.8),.06,.62+.05*u,-95-u*5,.32,0,1.2,.0,.26,.5,.5,.5,1.1,q,u*.42,0]);sh=4*q
        k=eo((t-wt('hundred','l8')+.3)/1.6);ov=lambda c:panel(c,'INTO DEEP SPACE AT',f'{int(107000*k):,} KM/H','7FD4FF',cl(k*8)) if k>0 else None
    elif t<G0:
        k=(t-F0)/(G0-F0);sn=.15+.75*ei(k*1.1)
        if t<F1:u=t-F0;P=[-.15-u*.03,.42,-4.2+u*.4,.06,.12,.70]
        else:u=t-F1;P=[-.5+.08*u,.22,1.8+u*.3,-.22,.13,.62]
        a=shade('land',t,P+[.12,.34,0,sn,ei((k-.1)*1.1)*.95,-2,.8,1.35,.75]);ex=1.12;T=lp(15,-18,ei(k*1.15));ov=lambda c:panel(c,'AVERAGE TEMPERATURE',f'{T:.0f}°C'.replace('-','−'),'7FD4FF')
    elif t<H0:
        k=(t-G0)/(H0-G0);T=lp(-18,-73,ei(k*1.7))
        if t<G1:u=t-G0;ic=lp(.25,.95,ei(u/(G1-G0)*1.05));a=shade('globe',t,[0,.04,.80+.03*u,-30+u*6,.35,ic,.25*(1-ic),.55,.20,-.75,.45,.35,1,0,u*.01,0])
        else:u=t-G1;P=[.1,.16+.10*u,-1+u*.5,.05,-.02-.03*u,.75];a=shade('land',t,P+[.12,.34,0,1.05,1,-2,.9,1.5,.35]);ex=1.05
        ov=lambda c:panel(c,'ONE YEAR LATER',f'{T:.0f}°C'.replace('-','−'),'7FD4FF')
    elif t<I0:
        u=t-H0;q=ei(u/2.5);a=shade('vent',t,[lp(6.6,.05,q),lp(.4,1,q),1.32-.045*max(0,u-2),.05*math.sin(u*.5),1]);ex=lp(.75,.86,q)
    elif t<K0:
        u=t-I0;a=shade('globe',t,[0,.08,.62-.13*u,40+u*3,.3,1,0,.32,.13,-.75,.5,.3,1.1,0,.2+u*.02,.55*ei((u-.9)/.8)])
    else:
        u=t-K0;a=shade('vent',t,[-.62+.03*u,1,.78-.035*u,.16,0]);ex=.86*(1-ei((t-END+.75)/.7))
    b=max([0]+[c for c in CUT if c<=t]);f=post(a,ex,int(t*FPS),gr)
    if sh>.5:
        q=np.random.default_rng(int(t*FPS));dx,dy=q.uniform(-sh,sh,2);z=1+sh/350;f=cv2.warpAffine(f,np.float32([[z,0,dx+540*(1-z)],[0,z,dy+960*(1-z)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    f=np.ascontiguousarray(f);c=C.Context(surf(f))
    if ov:ov(c)
    caps(c,t);del c
    f=f[...,:3]
    if b in(2.3,E1,J1) and t-b<.12:f=cv2.addWeighted(f,1,np.full_like(f,255),.45*(1-(t-b)/.12),0)
    return cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
if __name__=='__main__':
    if sys.argv[1]=='still':
        fs=[cv2.resize(frame(float(x)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];n=7;fs+=[fs[0]*0]*(-len(fs)%n);cv2.imwrite('sheet.jpg',np.vstack([np.hstack(fs[i:i+n]) for i in range(0,len(fs),n)])[...,::-1],[1,88])
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 17 -preset veryfast -threads 2 -pix_fmt yuv420p tmp_{o}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f/FPS).tobytes())
        p.stdin.close()
        if p.wait()==0:os.rename('tmp_'+o,o)
