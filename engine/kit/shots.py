from anna import *
import time
OUT=os.environ.get('OUT','/home/claude/h2/img');os.makedirs(OUT,exist_ok=True)
def tilt(H,a,nod=0):
    nk=H['co'][H['grp']('joint-neck')].mean(0);c=H['co'];w=ss(nk[2]-.005,nk[2]+.075,c[:,2])*(abs(c[:,0])<.16);t=a*w;x,z=c[:,0]-nk[0],c[:,2]-nk[2];c[:,0]=nk[0]+x*np.cos(t)+z*np.sin(t);c[:,2]=nk[2]-x*np.sin(t)+z*np.cos(t)
    t=nod*w;y,z=c[:,1]-nk[1],c[:,2]-nk[2];c[:,1]=nk[1]+y*np.cos(t)-z*np.sin(t);c[:,2]=nk[2]+y*np.sin(t)+z*np.cos(t)
def skirt(mat):
    V=[];Q=[];n=72;m=16
    for r in range(m):
        t=r/(m-1);z=1.02-.50*t
        for i in range(n):a=2*math.pi*i/n;f=1+.045*t*math.sin(a*9+1.3*math.sin(a*2))+.02*t*math.sin(a*23);V.append(((.165+.075*t)*math.cos(a)*f,.01+(.125+.075*t)*math.sin(a)*f,z+.008*math.sin(a*5)*t))
    for r in range(m-1):
        for i in range(n):Q.append((r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i))
    return mesh('skirt',V,Q,mat,1)
def anna(look,a=0,nod=0,expr=None,n=15000,part=-.018,cover=.35,full=True,seed=2):
    H=human(expr or {'eyebrows-left-inner-up':.2,'eyebrows-right-inner-up':.2,'mouth-depression':.25,'eye-left-opened-up':.35,'eye-right-opened-up':.35});b=None
    if a or nod:
        # keep the untilted eye centres for scalp logic simple: tilt before everything
        tilt(H,a,nod)
    b=body(H);eyes(H,look=look);brows_lashes(H,b);c,k=coat(H,b)
    pass
    hair(H,b,n=n,solid=[c,k],part=part,cover=cover,seed=seed);return H
def corridor(cy,lamp=1.):
    """hotel corridor seen from the door; camera plane at y=cy"""
    def surf(name,col,rough,bump=.0,sc=40.,stain=.5):
        s=N(name);tc=s.n('ShaderNodeTexCoord').outputs['Object'];nz=s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':2.2,'Detail':9.,'Roughness':.65}).outputs['Fac'];m=s.n('ShaderNodeMix',data_type='RGBA');I=[i for i in m.inputs if i.enabled];s.t.links.new(s.n('ShaderNodeMapRange',{'Value':nz,'From Min':.42,'From Max':.72,'To Min':0.,'To Max':stain}).outputs[0],I[0]);I[1].default_value=(*col,1);I[2].default_value=(col[0]*.35,col[1]*.30,col[2]*.22,1)
        n2=s.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':sc,'Detail':4.}).outputs['Fac'];s.set(Base_Color=[o for o in m.outputs if o.enabled][0],Roughness=rough,Normal=s.n('ShaderNodeBump',{'Height':n2,'Strength':.35,'Distance':.004}).outputs['Normal']);return s.m
    def box(x0,x1,y0,y1,z0,z1,mat):
        V=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];return mesh('b',V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat,0,False)
    up=surf('wall',(.42,.36,.24),.75);lo=surf('dado',(.09,.13,.10),.5);cl=surf('ceil',(.40,.37,.30),.9);wd=surf('wood',(.20,.075,.035),.38,sc=12);tr=surf('trim',(.30,.26,.19),.5)
    f=N('floor');tc=f.n('ShaderNodeTexCoord').outputs['Object'];ch=f.n('ShaderNodeTexChecker',{'Vector':tc,'Scale':3.2});ch.inputs['Color1'].default_value=(.30,.27,.21,1);ch.inputs['Color2'].default_value=(.018,.018,.016,1);nz=f.n('ShaderNodeTexNoise',{'Vector':tc,'Scale':6.,'Detail':8.}).outputs['Fac'];f.set(Base_Color=ch.outputs[0],Roughness=f.n('ShaderNodeMapRange',{'Value':nz,'From Min':.3,'From Max':.7,'To Min':.10,'To Max':.45}).outputs[0])
    y0,y1=cy-.3,cy+13;w=.98
    box(-w-.1,w+.1,y0,y1,-.1,0,f.m);box(-w-.1,w+.1,y0,y1,2.45,2.55,cl);box(-w-.1,w+.1,y1,y1+.1,0,2.5,up)
    for s in(-1,1):
        a,b=sorted((s*w,s*(w+.1)));box(a,b,y0,y1,1.02,2.5,up);box(a,b,y0,y1,0,1.0,lo);a,b=sorted((s*(w-.018),s*w));box(a,b,y0,y1,.985,1.045,tr);box(a,b,y0,y1,0,.13,tr)
        for i in range(5):
            y=cy+1.15+i*2.3+(s>0)*.75;a,b=sorted((s*(w-.03),s*w));box(a,b,y,y+.86,0,2.06,wd);a,b=sorted((s*(w-.045),s*w));[box(a,b,q,q+.07,0,2.12,tr) for q in(y-.07,y+.86)];box(a,b,y-.07,y+.93,2.05,2.12,tr);a,b=sorted((s*(w-.085),s*(w-.03)));box(a,b,y+.08,y+.12,.98,1.05,tr)
    # lamps
    for i,(y,p) in enumerate(((cy+2.35,1.),(cy+6.2,.55),(cy+10.,.30))):
        e=N('lamp');e.set(Emission_Color=(1,.66,.34,1),Emission_Strength=16.*p*lamp,Base_Color=(0,0,0,1));bpy.ops.mesh.primitive_uv_sphere_add(radius=.12,location=(0,y,2.40));o=bpy.context.object;o.scale=(1,1,.45);o.data.materials.append(e.m);light('AREA',(0,y,2.32),(0,y,0),34*p*lamp,.24,(1,.66,.36))
def fisheye(loc,to,fov=150,lens=None,roll=0):
    o=cam(loc,to,50,roll=roll);c=o.data;c.type='PANO'
    for q in(c,getattr(c,'cycles',None)):
        try:q.panorama_type='FISHEYE_EQUIDISTANT';q.fisheye_fov=math.radians(fov)
        except Exception:pass
    return o
def peep(name,d,a=0,empty=False,fov=125,spp=40,px=960,front=1.,expr=None,n=15000,cover=.35,h=1.50,nod=0,to=1.40,seed=2,lamp=1.):
    t=time.time();reset();z=h
    if not empty:H=anna((0,-d,z),a,nod,expr,n=n,cover=cover,seed=seed)
    corridor(-d,lamp);light('AREA',(.0,-d+.02,z-.30),(0,0,1.46),3.4*front*max(d,.45)**2*2.2,.10,(.55,.72,1))
    fisheye((0,-d,z),(0,-d+1,z+(to-1.5)*1.0),fov);render(f'{OUT}/{name}.png',px,px,spp,amb=(.004,.004,.005),exp=.55);print(name,round(time.time()-t),flush=True)
def close(name,w,h,spp=90,pct=100,front=1.,bright=.55,lens=78,dist=.80,a=.0):
    """the cover: her face, inches away"""
    t=time.time();reset();H=anna((0,-dist,1.48),a,0,{'eyebrows-left-inner-up':.15,'eyebrows-right-inner-up':.15,'mouth-depression':.2,'eye-left-opened-up':.55,'eye-right-opened-up':.55},n=30000,cover=.22,full=False);e=H['el'][2]
    light('AREA',(-.30,-.80,e-.42),(-.01,-.05,e-.02),7.5*front,.16,(.55,.74,1));light('AREA',(-.55,.75,e+.55),(0,0,e),30,.30,(1,.60,.28));light('AREA',(.75,.45,e+.1),(0,0,e),12,.2,(1,.22,.12))
    cam((0,-dist,e-.03),(0,0,e-.055),lens,dof=dist-.115,f=4.,roll=.09);render(f'{OUT}/{name}.png',w,h,spp,pct,amb=(.002,.003,.006),exp=bright);print(name,round(time.time()-t),flush=True)
def happy(name,w=590,h=810,spp=90):
    t=time.time();reset();H=human({'mouth-corner-puller':.75,'mouth-elevation':.15,'eye-left-slit':.05,'eye-right-slit':.05});tilt(H,.10);b=body(H,.2);eyes(H,look=(.0,-2,1.5));brows_lashes(H,b);c,k=coat(H,b);hair(H,b,n=22000,solid=[c,k],part=.004,cover=-.55,length=.38);e=H['el'][2]
    light('AREA',(.9,-1.3,e+.45),(0,0,e),30,.9,(1,.80,.60));light('AREA',(-.9,.8,e+.45),(0,0,e),48,.35,(1,.58,.25));light('AREA',(-1.2,-.9,e),(0,0,e),7,1.,(.75,.62,.9))
    s=bpy.context.scene;cam((0,-1.55,e-.0),(0,0,e-.05),78,dof=1.42,f=6.);g=N('bg');tc=g.n('ShaderNodeTexCoord').outputs['Generated'];r=g.n('ShaderNodeValToRGB',{'Fac':g.n('ShaderNodeSeparateXYZ',{'Vector':tc}).outputs['Z']});E_=r.color_ramp.elements;E_[0].color=(.10,.06,.10,1);E_[1].color=(.12,.10,.30,1)
    for q,col in((.44,(.30,.12,.13,1)),(.47,(1.,.55,.20,1)),(.60,(.95,.32,.16,1)),(.78,(.42,.15,.26,1))):x=E_.new(q);x.color=col
    g.set(Base_Color=(0,0,0,1),Emission_Color=r.outputs[0],Emission_Strength=1.3);mesh('sky',[(-4,5,e-2.6),(4,5,e-2.6),(4,5,e+2.6),(-4,5,e+2.6)],[(0,1,2,3)],g.m,0,False);render(f'{OUT}/{name}.png',w,h,spp,exp=.35,amb=(.10,.07,.08));print(name,round(time.time()-t),flush=True)
if __name__=='__main__':
    W=sys.argv[1]
    J=dict(
     cover=lambda:close('cover',1080,1920,36,70),
     happy=lambda:happy('happy',590,810,40),
     scare=lambda:peep('scare',.40,-.16,fov=118,spp=40,front=1.7,lamp=.45,cover=.12,expr={'mouth-corner-puller':.95,'mouth-elevation':.2,'eye-left-opened-up':1.,'eye-right-opened-up':1.,'eyebrows-left-inner-up':.0,'eyebrows-right-inner-up':.0,'eyebrows-left-down':.5,'eyebrows-right-down':.5},nod=.06),
     far=lambda:peep('far',1.55,spp=32,lamp=.75),
     empty=lambda:peep('empty',1.2,empty=True,spp=32,lamp=.75),
     near=lambda:peep('near',.78,.50,spp=32,lamp=.6,front=1.1),
     tilt=lambda:[peep(f'tilt{i}',1.05,.44*(i/7)**1.5,px=720,spp=22,lamp=.7,n=11000) for i in range(8)])
    for w in W.split(','):J[w]()
