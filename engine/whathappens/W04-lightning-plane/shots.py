# W04 man (not Anna): about 30, short black hair, clean shaved, pale denim jacket, in a plane seat by the window. OUT=$PWD/img python3 shots.py [q] [names]
import sys,time,os;K='/home/claude/kit';sys.path.insert(0,K)
src=open(K+'/anna.py').read().replace("gender=0.0,age=.50,muscle=.45,weight=.40","gender=1.0,age=.54,muscle=.55,weight=.46").replace("asian=.15,caucasian=.77,african=.08","asian=.55,caucasian=.35,african=.10")
src=src.replace('(.60,.36,.26,1),(.70,.50,.42,1)','(.44,.25,.16,1),(.55,.35,.25,1)');exec(compile(src,'anna','exec'))
sh=open(K+'/shots.py').read();exec(sh[sh.index('def tilt('):sh.index('def skirt(')])
src1=open('/home/claude/socialmedia/engine/whathappens/W01-hole-through-earth/shots.py').read();exec(src1[src1.index('def shorthair('):src1.index('def pants(')].replace('30000,.009','16000,.0035').replace('46000,.026','60000,.020').replace('n,.026','n,.022').replace('n=46000','n=60000').replace('(.05,.20,.40)','(.10,.42,.55)').replace('    grow(be','    0 and grow(be'))
#w3=open('/home/claude/socialmedia/engine/whathappens/W03-fall-from-space/shots.py').read();
w3=open('/home/claude/socialmedia/engine/whathappens/W03-fall-from-space/shots.py').read();exec(w3[w3.index('def short('):w3.index('def plain(')].replace('L=.030*(.75','L=.019*(.65').replace('r=.0035','r=.0014').replace('+nr*L*u','+(nr*.75+np.array([.12,.25,.45]))*L*u').replace('ey[2]+.060','ey[2]+.066'))
OUT=os.environ['OUT'];A=sys.argv[1:];q='q' in A;A=[a for a in A if a!='q'];t0=time.time()
def em(name,col,k):s=N(name);s.set(Base_Color=(0,0,0,1),Emission_Color=(*col,1),Emission_Strength=k);return s.m
def rbox(name,c,s,mat,bev=.03,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);m=o.modifiers.new('b','BEVEL');m.width=min(bev,min(s)*.48);m.segments=5;bpy.ops.object.shade_smooth();o.data.materials.append(mat);return o
def seat(x,y,e,mat,mh):
    rbox('back',(x,y+.20,e-.42),(.46,.13,.86),mat,.06,(-.06,0,0));rbox('head',(x,y+.205,e+.03),(.34,.11,.24),mh,.05,(-.03,0,0))
    for s in(-1,1):rbox('arm',(x+s*.255,y-.12,e-.62),(.055,.44,.05),plain('arm%d'%s,(.10,.11,.13),.4),.02)
def cabin(e,xo=0,flash=False,lights=1.,seatonly=False):
    """window wall at x=xo-.40; everything relative to the man's eye height e"""
    f=plain('fab',(.035,.07,.13),.85);fh=plain('fabh',(.05,.14,.20),.7);seat(0,0,e,f,fh)
    if seatonly:return
    wl=plain('wall',(.62,.62,.60),.55);fr=plain('frame',(.50,.50,.49),.4);X=-.40-xo*.5*0
    X=xo-.40
    # wall with real window holes, slightly curved
    ys=[.20+.53*i for i in range(-2,7)];V=[];Q=[];n=32;zw=e-.10
    px=lambda z:X+.10*max(0,z-e-.18)**1.3*2.2
    for i,y0 in enumerate(ys):
        b=len(V)
        for (hw,hh,pw) in((.265,.27,60.),(.125,.185,3.2)):
            for k in range(n):
                a=2*math.pi*k/n;c,s=math.cos(a),math.sin(a);r=(abs(c)**pw+abs(s)**pw)**(-1/pw) if pw<9 else 1/max(abs(c),abs(s));V.append((X,y0-.03+c*r*hw,zw+s*r*hh))
        for k in range(n):Q.append((b+k,b+(k+1)%n,b+n+(k+1)%n,b+n+k))
        b2=len(V)
        for k in range(n):x,y,z=V[b+n+k];V.append((x-.055,y0-.03+(y-y0+.03)*.90,zw+(z-zw)*.92))
        for k in range(n):Q.append((b+n+k,b+n+(k+1)%n,b2+(k+1)%n,b2+k))
    zz=[e-1.25,zw-.27];[mesh('wl2',[(X,-2,a),(X,6,a),(X,6,c),(X,-2,c)],[(0,1,2,3)],wl,0,False) for a,c in[zz]]
    zz=np.linspace(zw+.27,e+.8,14);mesh('wl3',[(px(z),y,z) for z in zz for y in(-2,6)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(13)],wl,0,True)
    mesh('wall',V,Q,wl,0,False)
    s=N('sky');tc=s.n('ShaderNodeTexCoord').outputs['Object'];nz=s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':5.,'Detail':7.}).outputs['Fac'];r=s.n('ShaderNodeValToRGB',{'Fac':nz});E=r.color_ramp.elements;E[0].position=.35;E[1].position=.7
    E[0].color,E[1].color=((.45,.62,1,1),(1,1,1,1)) if flash else ((.010,.020,.045,1),(.07,.13,.25,1));s.set(Base_Color=(0,0,0,1),Emission_Color=r.outputs[0],Emission_Strength=9. if flash else 1.6)
    mesh('sky',[(X-.07,-2,e-1),(X-.07,5,e-1),(X-.07,5,e+1),(X-.07,-2,e+1)],[(0,1,2,3)],s.m,0,False)
    # bins, ceiling, light strips, other side
    w2=plain('bin',(.66,.66,.66),.35);rbox('bin',(xo-.02,2,e+.72),(.62,7,.36),w2,.10);rbox('binr',(xo+2.55,2,e+.72),(.62,7,.36),w2,.10);rbox('ceil',(xo+1.2,2,e+1.05),(3.4,7,.05),w2);rbox('wallr',(xo+2.95,2,e),(.08,7,3),wl);rbox('floor',(xo+1.2,2,e-1.25),(3.4,7,.05),plain('carp',(.03,.04,.07),.9));rbox('endw',(xo+1.2,5.4,e),(3.4,.06,3),plain('endw',(.30,.33,.38),.6))
    st=em('strip',(1.,.72,.42) ,5.*lights+.02);rbox('st1',(xo+.31,2,e+.56),(.02,7,.035),st,.005);rbox('st2',(xo+2.22,2,e+.56),(.02,7,.035),st,.005)
    for x in(xo+.5,xo+1.0,xo+1.62,xo+2.12,xo+2.6):
        if abs(x)>.2:seat(x,0,e,f,fh) if x<xo+1.3 else None
    for k in range(1,5):
        for x in(xo,xo+.5,xo+1.,xo+1.62,xo+2.12,xo+2.6):seat(x,.82*k,e,f,fh)
def plain(name,col,rough=.5,metal=0.):s=N(name);s.set(Base_Color=(*col,1),Roughness=rough,Metallic=metal);return s.m
FEAR={'mouth-open':.38,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-inner-up':1.,'eyebrows-right-inner-up':1.}
CALM={'mouth-open':.08,'eye-left-opened-up':.45,'eye-right-opened-up':.45,'eyebrows-left-inner-up':.5,'eyebrows-right-inner-up':.5}
def build(look,a,nod,expr):reset();H=human(expr);tilt(H,a,nod);b=body(H,.3);eyes(H,look=look,iris=(.07,.035,.015));brows_lashes(H,b);coat(H,b,col=(.030,.060,.11));short(H,90000);m_=H['mouth'];bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=(m_[0],H['P'][(abs(H['P'][:,0]-m_[0])<.02)&(abs(H['P'][:,2]-m_[2])<.02)][:,1].min()+.030,m_[2]-.004));o_=bpy.context.object;o_.scale=(.024,.014,.018);o_.data.materials.append(plain('mth',(.035,.008,.007),.6));[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('Cylinder')];return H,(H['el']+H['er'])/2
def go(name,cl,ct,lens,L,wh,pct,amb,exp,tr=False,spp=28):
    if A and name not in A:return
    cam(cl,ct,lens);ls=[light('AREA',p,d,w,s,c) for p,d,w,s,c in L]
    for l in ls:l.visible_glossy=False;l.visible_camera=False
    render(f'{OUT}/{name}.png',*wh,12 if q else spp,25 if q else pct,tr,amb,exp=exp);[bpy.data.objects.remove(l) for l in ls];print(name,round(time.time()-t0),flush=True)
def clear(keep):[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name not in keep]
V=(1080,1920);ICE=(.70,.84,1.);WARM=(1.,.78,.55);want=lambda *n:not A or set(A)&set(n)
def lit(e,f,k=1.):  # cabin lights: warm from above, or the flash from the window
    if f:return [((-.37,-.28,e-.05),(0,-.08,e-.02),30,.34,ICE),((-.3,-1.1,e+.2),(0,0,e-.05),9,.5,ICE),((.9,-.5,e+.4),(0,0,e),3,.4,WARM)]
    return [((.25,-.55,e+.55),(0,-.05,e-.05),7*k,.30,WARM),((-.37,-.3,e-.05),(0,-.08,e-.02),2.2,.3,(.4,.6,1)),((.5,-1.2,e-.1),(0,0,e-.1),3*k,.6,(.9,.85,.85))]
if want('cab','cabf','cabd','seat'):
    H,e=build((-.9,-1.2,1.62),-.03,.0,FEAR);z=e[2];keep=[o.name for o in bpy.data.objects];c1,c2=(.34,-1.05,z+.03),(-.085,0,z-.075)
    for n,f,l in(('cab',0,1.),('cabf',1,.6),('cabd',0,.0)):
        if want(n):clear(keep);cabin(z,0,f,l);go(n,c1,c2,31,lit(z,f,l),V,90,(.03,.035,.05) if l else (.008,.012,.022),.1 if f else .55)
    if want('seat'):clear(keep);cabin(z,seatonly=True);go('seat',(0,-1.9,z-.02),(0,0,z-.16),58,[((-.8,-1.4,z+.6),(0,0,z-.1),38,.7,(1,.96,.9)),((.9,-.9,z),(0,0,z-.1),14,.6,(.5,.72,1)),((.5,.9,z+.6),(0,0,z),20,.4,ICE)],(1000,1200),80,(.07,.08,.10),.5,True)
if want('face','facen'):
    H,e=build((.02,-.9,1.60),.05,-.02,dict(FEAR,**{'mouth-open':.55}));z=e[2];keep=[o.name for o in bpy.data.objects]
    for n,f in(('face',1),('facen',0)):
        if want(n):clear(keep);cabin(z,0,f,.5);go(n,(.20,-.66,z+.0),(-.10,0,z-.02),27,lit(z,f,.8),V,90,(.02,.025,.04),-.1 if f else .5,spp=34)
if want('aisle'):
    H,e=build((.1,-1.,1.60),.02,.0,CALM);z=e[2];cabin(z,-1.0,0,1.);go('aisle',(-.30,-1.05,z+.06),(.12,0,z-.06),30,lit(z,0,1.1),V,80,(.05,.05,.06),.5)
