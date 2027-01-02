# generic airliner (own design, no brand), transparent stills. OUT=img python3 plane.py [q] [names]
import sys,os,time;sys.path.insert(0,'/home/claude/kit');from anna import *
q='q' in sys.argv;A=[a for a in sys.argv[1:] if a!='q'];OUT=os.environ['OUT'];reset()
def mt(n,c,r=.3,m=0.,e=0,ec=None):
    s=N(n);s.set(Base_Color=(*c,1),Roughness=r,Metallic=m,Coat_Weight=.5,Coat_Roughness=.1)
    if e:s.set(Emission_Color=(*ec,1),Emission_Strength=e)
    return s.m
white=mt('w',(.72,.75,.80),.28);blue=mt('b',(.008,.085,.16),.25);grey=mt('g',(.38,.41,.46),.35,.3);dark=mt('d',(.006,.008,.012),.08);metal=mt('m',(.62,.64,.68),.18,1.);win=mt('win',(.05,.04,.03),.2,0,5.,(1,.66,.30));gold=mt('gold',(.85,.42,.03),.3)
R0=1.95
def prof(x):   # x 0 nose .. 38 tail: radius, centre height
    if x<7:u=x/7;r=R0*math.sqrt(max(0,1-(1-u)**2.25))**1.05;return max(r,.02),-.42*(1-u)**2
    if x>25:u=(x-25)/13;return R0*(1-.86*u**1.55),.95*u**1.5
    return R0,0
M=420;n=96;X=[7*(i/60)**1.6 for i in range(60)]+list(np.linspace(7,38,M-60));V=[];Q=[]
for x in X:
    r,z=prof(x)
    for k in range(n):a=2*math.pi*k/n;V.append((-x,r*math.cos(a),z+r*math.sin(a)*1.04))
Q=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(X)-1) for k in range(n)];Q+=[tuple(range(n)),tuple(range((len(X)-1)*n,len(X)*n))]
f=mesh('fus',V,Q,white)
for m in(blue,dark,gold):f.data.materials.append(m)
for p in f.data.polygons:
    x,y,z=p.center;x=-x;r,zc=prof(x);h=(z-zc)/r;a=abs(y)/r
    if h<-.34+.0*x:p.material_index=1
    elif h<-.28:p.material_index=3
    if x>29.5+(z-zc)*-1.2:p.material_index=1
    if 1.75<x<3.05 and .34+.06*(3-x)<h<.80-.0*x and (a>.06) and not .55<a<.60:p.material_index=2
def oval(x,ang,s,w,h):
    r,z=prof(x);c=np.array([-x,s*(r+.008)*math.cos(ang),z+(r+.008)*math.sin(ang)*1.04]);up=np.array([0,-s*math.sin(ang),math.cos(ang)]);return [tuple(c+np.array([1,0,0])*w*math.copysign(abs(math.cos(t))**.7,math.cos(t))+up*h*math.copysign(abs(math.sin(t))**.7,math.sin(t))) for t in np.linspace(0,2*math.pi,20,endpoint=False)]
for s in(1,-1):
    V=[];Q=[]
    for i in range(46):
        x=5.6+.53*i
        if x>29 or i in(20,):continue
        b=len(V);V+=oval(x,.20,s,.125,.19);Q.append(tuple(range(b,b+20)))
    mesh('win',V,Q,win,0,False)
    for x in():
        V=oval(x,.10,s,.42,.95);mesh('door',V,[tuple(range(20))],mt('dr',(.60,.63,.68),.4),0,False)
def foil(c,t,k=40):
    u=(1-np.cos(np.linspace(0,math.pi,k)))/2;y=5*t*(.2969*np.sqrt(u)-.126*u-.3516*u**2+.2843*u**3-.1036*u**4);return [(-x*c,z*c) for x,z in zip(u,y)]+[(-x*c,-z*c*.6) for x,z in list(zip(u,y))[-2:0:-1]]
def loft(name,secs,mat,vert=False):
    V=[];Q=[];k=0
    for (x,y,z,c,t) in secs:
        P=foil(c,t);k=len(P);V+=[((x+a,y+b,z) if vert else (x+a,y,z+b)) for a,b in P]
    for i in range(len(secs)-1):Q+=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for j in range(k)]
    Q+=[tuple(range(k)),tuple(range((len(secs)-1)*k,len(secs)*k))];o=mesh(name,V,Q,mat);o.data.shade_auto_smooth() if hasattr(o.data,'shade_auto_smooth') else None;return o
for s in(1,-1):
    loft('wing',[(-12.6,s*1.2,-1.0,7.6,.13),(-15.4,s*6.2,-.55,4.6,.12),(-20.6,s*16.6,.55,1.75,.10)],grey)
    loft('let',[(-20.6,s*16.6,.55,1.75,.10),(-21.2,s*17.2,.95,1.35,.09),(-22.2,s*17.6,2.5,.65,.08)],blue)
    loft('stab',[(-33.4,s*.5,1.0,3.6,.09),(-36.4,s*6.2,1.6,1.4,.09)],grey)
    # engine
    V=[];Q=[];n_=64;pr=[(0,.98),(-.10,1.10),(-.45,1.20),(-1.4,1.22),(-2.6,1.05),(-3.5,.82),(-3.5,.70),(-2.2,.72)]
    c=np.array([-12.0,s*5.6,-2.15])
    def rev(pr,mat):
        V=[tuple(c+np.array([x,r*math.cos(2*math.pi*k/n_),r*math.sin(2*math.pi*k/n_)])) for x,r in pr for k in range(n_)];return mesh('eng',V,[(i*n_+k,i*n_+(k+1)%n_,(i+1)*n_+(k+1)%n_,(i+1)*n_+k) for i in range(len(pr)-1) for k in range(n_)],mat)
    rev(pr[1:],blue);rev([(-.9,.92),(-.1,.93),(.03,1.0),(-.02,1.08),(-.16,1.135)],metal);rev([(-.9,.93),(-.9,.25),(-.55,.16),(-.25,.001)],dark);rev([(-3.3,.60),(-4.2,.42),(-4.9,.05)],grey)
    for k in range(22):
        a=2*math.pi*k/22;d=np.array([0,math.cos(a),math.sin(a)]);e=np.array([.10,-math.sin(a)*.10,math.cos(a)*.10]);mesh('bl',[c+d*.22+[-.75,0,0]-e*.5,c+d*.22+[-.75,0,0]+e*.5,c+d*.92+[-.75,0,0]+e*1.2,c+d*.92+[-.75,0,0]-e*1.2],[(0,1,2,3)],grey,0,False)
    loft('pyl',[(-12.9,s*5.6,-1.25,3.6,.10),(-13.9,s*5.6,-.55,3.6,.10)],grey,True)
loft('fin',[(-29.6,0,1.9,6.6,.10),(-35.4,0,8.0,2.5,.09)],blue,True)
loft('fin2',[(-34.0,0,6.5,3.05,.102),(-34.6,0,7.15,2.8,.10)],gold,True)
t=time.time()
CO=(.72,.84,1.)
def go(name,cl,ct,lens,L,wh,pct,amb,exp,ortho=0,roll=0):
    if A and name not in A:return
    o=cam(cl,ct,lens,roll=roll);o.data.clip_end=500
    if ortho:o.data.type='ORTHO';o.data.ortho_scale=ortho
    ls=[light('AREA',p,d,w,s,c) for p,d,w,s,c in L];render(f'{OUT}/{name}.png',*wh,10 if q else 30,25 if q else pct,True,amb,exp=exp);[bpy.data.objects.remove(l) for l in ls];print(name,round(time.time()-t),flush=True)
C=(-17,0,0);NI=[((-5,30,35),C,26000,14,(.62,.78,1)),((-45,-30,18),C,16000,10,(.50,.70,1)),((20,-10,-22),C,5000,16,(.30,.45,.8))];FL=[((9,2,7),(-6,0,0),30000,2,CO),((-5,30,35),C,30000,14,CO),((-45,-30,18),C,14000,10,CO)];DY=[((10,40,60),C,90000,14,(1,.95,.86)),((-50,-40,20),C,30000,20,(.75,.86,1))]
am=(.045,.06,.10)
go('p34',(20,19,-6.5),(-13.5,-.5,.6),34,NI,(1600,1600),90,am,.5);go('p34f',(20,19,-6.5),(-13.5,-.5,.6),34,FL,(1600,1600),90,am,.6)
go('side',(-19,60,1),(-19,0,1),50,[((-10,50,30),(-19,0,0),60000,20,(.9,.95,1)),((-19,40,-20),(-19,0,0),12000,20,(.5,.7,1))],(2000,800),90,(.10,.13,.18),.5,16.6)
go('top',(-19,0,60),(-19,.001,0),50,[((-10,20,50),(-19,0,0),60000,20,(1,1,1))],(800,800),60,(.2,.2,.2),.6,41)
go('topb',(-19,0,60),(-19,.001,0),50,[((-10,20,50),(-19,0,0),60000,20,(1,1,1))],(1400,1400),90,(.2,.2,.2),.5,41)
go('rear',(-58,-17,9),(-18,0,.6),40,NI,(1600,1600),80,am,.6)
go('tip',(-8.5,24.5,3.6),(-20.5,11.2,-.6),30,FL[1:]+[((-20,20,5),(-20,16,.6),9000,1,CO)],(1080,1920),80,am,.5)
go('dayp',(14,-30,10),(-18,0,.8),38,DY,(1600,1200),80,(.30,.42,.60),.3)
